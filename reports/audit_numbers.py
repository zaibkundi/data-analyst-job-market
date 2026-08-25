"""
audit_numbers.py — print every figure that reports/02-data-audit.md needs.

WHY THIS EXISTS
The audit document has blanks in it that look like <total_rows>. This script
prints the real value for each one, using the same label. Run it once, then
either find-and-replace each blank yourself, or paste the whole output back
into chat and have the document filled in for you.

The numbers must come from your actual download. Inventing them would make the
document worthless and, published on GitHub, actively damaging.

USAGE
    python audit_numbers.py
    python audit_numbers.py path/to/data_jobs.csv

If no path is given, it searches the usual places. It prints a clear message
rather than a traceback if it cannot find the file or a column it needs.
"""
import ast
import glob
import os
import sys

try:
    import pandas as pd
except ImportError:
    sys.exit("pandas is not installed. Run:  pip install pandas")


# --------------------------------------------------------------- find the file
SEARCH = [
    "data/raw/*.csv", "data/raw/*.parquet",
    "data/*.csv", "data/*.parquet",
    "*.csv", "*.parquet",
    "../data/raw/*.csv", "../data/raw/*.parquet",
]

def locate():
    if len(sys.argv) > 1:
        if not os.path.exists(sys.argv[1]):
            sys.exit(f"No file at {sys.argv[1]}")
        return sys.argv[1]
    hits = []
    for pattern in SEARCH:
        hits.extend(glob.glob(pattern))
    # biggest file wins — the raw dataset dwarfs any exported summary
    hits = sorted(set(hits), key=os.path.getsize, reverse=True)
    if not hits:
        sys.exit(
            "Could not find the data file.\n"
            "Looked in: data/raw/, data/, the current folder, and ../data/raw/\n"
            "Pass the path directly:  python audit_numbers.py path/to/file.csv"
        )
    if len(hits) > 1:
        print(f"[note] found {len(hits)} candidate files, using the largest:")
        for h in hits[:5]:
            print(f"       {h}  ({os.path.getsize(h)/1e6:.1f} MB)")
        print()
    return hits[0]


path = locate()
print(f"source file        = {os.path.basename(path)}")
print(f"file size on disk  = {os.path.getsize(path)/1e6:.1f} MB\n")

df = pd.read_parquet(path) if path.endswith(".parquet") else pd.read_csv(path)


# ------------------------------------------------- work out the column names
# Both candidate datasets get handled. First alias found wins.
ALIASES = {
    "role":      ["job_title_short", "title_short", "formatted_job_title"],
    "title":     ["job_title", "title"],
    "location":  ["job_location", "location"],
    "country":   ["job_country", "country"],
    "remote":    ["job_work_from_home", "remote_allowed", "work_from_home"],
    "salary":    ["salary_year_avg", "med_salary", "normalized_salary"],
    "sal_hour":  ["salary_hour_avg"],
    "sal_rate":  ["salary_rate", "pay_period"],
    "date":      ["job_posted_date", "posted_date", "original_listed_time"],
    "skills":    ["job_skills", "skills", "skill_abr"],
    "company":   ["company_name", "company", "name"],
    "no_degree": ["job_no_degree_mention"],
    "schedule":  ["job_schedule_type", "formatted_work_type"],
}

col = {}
for key, options in ALIASES.items():
    col[key] = next((c for c in options if c in df.columns), None)

missing_critical = [k for k in ("role", "salary", "skills") if col[k] is None]
if missing_critical:
    print("!! Could not identify these columns:", ", ".join(missing_critical))
    print("!! Actual columns in your file:")
    for c in df.columns:
        print("      ", c)
    sys.exit("\nAdd the correct name to the ALIASES dict above and re-run.")

print("detected columns:")
for k, v in col.items():
    if v:
        print(f"   {k:<10} -> {v}")
print()


def fmt(n):
    return f"{n:,}" if isinstance(n, int) else f"{n:,.1f}"


print("=" * 70)
print("COPY EVERYTHING BELOW THIS LINE")
print("=" * 70)
print()

# ------------------------------------------------------------ shape and grain
print(f"<total_rows>          = {fmt(len(df))}")
print(f"<total_columns>       = {fmt(len(df.columns))}")

if col["date"]:
    dates = pd.to_datetime(df[col["date"]], errors="coerce", utc=True).dt.tz_localize(None)
    print(f"<date_min>            = {dates.min():%d %B %Y}")
    print(f"<date_max>            = {dates.max():%d %B %Y}")
    by_month = dates.dt.to_period("M").value_counts().sort_index()
    print(f"<n_months>            = {len(by_month)}")
    print(f"<thinnest_month>      = {by_month.idxmin()} ({fmt(int(by_month.min()))} postings)")
    print(f"<fattest_month>       = {by_month.idxmax()} ({fmt(int(by_month.max()))} postings)")
    print(f"<last_month_count>    = {fmt(int(by_month.iloc[-1]))}")
    print(f"<median_month_count>  = {fmt(int(by_month.median()))}")

# ------------------------------------------------------------------- the role
roles = df[col["role"]].value_counts()
n_analyst = int(roles.get("Data Analyst", 0))
print(f"<n_distinct_roles>    = {len(roles)}")
print(f"<n_analyst>           = {fmt(n_analyst)}")
print(f"<pct_analyst>         = {100*n_analyst/len(df):.1f}")
print(f"<top_3_roles>         = " + "; ".join(
    f"{r} {fmt(int(n))}" for r, n in roles.head(3).items()))

# ----------------------------------------------------------------- duplicates
dupe_key = [c for c in (col["title"], col["company"], col["location"], col["date"]) if c]
n_exact = int(df.duplicated().sum())
n_key_dupe = int(df.duplicated(subset=dupe_key).sum()) if dupe_key else 0
print(f"<n_exact_dupes>       = {fmt(n_exact)}")
print(f"<n_key_dupes>         = {fmt(n_key_dupe)}   (key: {', '.join(dupe_key)})")
print(f"<pct_key_dupes>       = {100*n_key_dupe/len(df):.1f}")

# ---------------------------------------------------------------- missingness
print()
print("<missingness_table> — paste these rows into the table:")
print()
interesting = [c for c in df.columns]
rows = []
for c in interesting:
    n_null = int(df[c].isna().sum())
    rows.append((c, n_null, 100 * n_null / len(df)))
rows.sort(key=lambda r: -r[2])
for c, n_null, pct in rows:
    flag = "  <-- headline problem" if pct > 60 else ""
    print(f"| `{c}` | {fmt(n_null)} | {pct:.1f}% |{flag}")

# --------------------------------------------------------------------- salary
sal = pd.to_numeric(df[col["salary"]], errors="coerce")
present = sal.notna()
print()
print(f"<n_salary_present>    = {fmt(int(present.sum()))}")
print(f"<pct_salary_present>  = {100*present.mean():.1f}")
print(f"<pct_salary_missing>  = {100*(1-present.mean()):.1f}")
print(f"<salary_min_raw>      = {sal.min():,.0f}")
print(f"<salary_max_raw>      = {sal.max():,.0f}")
print(f"<salary_mean_raw>     = {sal.mean():,.0f}")
print(f"<salary_median_raw>   = {sal.median():,.0f}")

below = int((sal < 20000).sum())
above = int((sal > 500000).sum())
inside = int(sal.between(20000, 500000).sum())
print(f"<n_below_20k>         = {fmt(below)}")
print(f"<n_above_500k>        = {fmt(above)}")
print(f"<n_salary_usable>     = {fmt(inside)}")
print(f"<pct_salary_usable>   = {100*inside/len(df):.1f}")
guarded = sal[sal.between(20000, 500000)]
print(f"<salary_mean_guarded> = {guarded.mean():,.0f}")
print(f"<salary_median_guarded> = {guarded.median():,.0f}")
print(f"<mean_minus_median>   = {guarded.mean()-guarded.median():,.0f}")

if col["sal_rate"] and df[col["sal_rate"]].notna().any():
    print(f"<salary_rate_values>  = " + "; ".join(
        f"{k} {fmt(int(v))}" for k, v in
        df[col["sal_rate"]].value_counts().head(5).items()))

# --------------------------------------------------------------------- skills
sk = df[col["skills"]]
n_skills_null = int(sk.isna().sum())
print()
print(f"<pct_skills_missing>  = {100*n_skills_null/len(df):.1f}")
print(f"<n_skills_missing>    = {fmt(n_skills_null)}")


def parse_skills(v):
    if isinstance(v, list):
        return v
    if not isinstance(v, str) or not v.strip():
        return []
    try:
        out = ast.literal_eval(v)
        return out if isinstance(out, list) else [str(out)]
    except (ValueError, SyntaxError):
        return [p.strip() for p in v.split(",") if p.strip()]


parsed = sk.apply(parse_skills)
exploded = parsed.explode().dropna()
exploded = exploded[exploded.astype(str).str.strip() != ""]
raw_distinct = exploded.nunique()
normalised = exploded.astype(str).str.strip().str.lower()
norm_distinct = normalised.nunique()

print(f"<skill_rows_after_explode> = {fmt(len(exploded))}")
print(f"<n_distinct_skills_raw>    = {fmt(int(raw_distinct))}")
print(f"<n_distinct_skills_norm>   = {fmt(int(norm_distinct))}")
print(f"<n_casing_collisions>      = {fmt(int(raw_distinct - norm_distinct))}")
per_posting = parsed[parsed.map(len) > 0].map(len)
print(f"<avg_skills_per_posting>   = {per_posting.mean():.1f}")
print(f"<min_skills_per_posting>   = {int(per_posting.min())}")
print(f"<max_skills_per_posting>   = {int(per_posting.max())}")
print(f"<top_5_skills>             = " + "; ".join(
    f"{s} {fmt(int(n))}" for s, n in normalised.value_counts().head(5).items()))

# ------------------------------------------------------------------ geography
if col["country"]:
    ctry = df[col["country"]].value_counts()
    print()
    print(f"<n_countries>         = {len(ctry)}")
    print(f"<top_country>         = {ctry.index[0]}")
    print(f"<top_country_n>       = {fmt(int(ctry.iloc[0]))}")
    print(f"<top_country_pct>     = {100*ctry.iloc[0]/len(df):.1f}")
    print(f"<n_countries_under_100> = {int((ctry < 100).sum())}")

if col["location"]:
    loc = df[col["location"]].value_counts()
    print(f"<n_distinct_locations> = {fmt(len(loc))}")
    print(f"<top_location>        = {loc.index[0]} ({fmt(int(loc.iloc[0]))})")
    placeholder_locs = [l for l in loc.index[:60]
                        if str(l).strip().lower() in
                        ("anywhere", "remote", "united states", "worldwide", "n/a")]
    for p in placeholder_locs:
        print(f"<nonplace_location>   = '{p}' appears {fmt(int(loc[p]))} times")
    if not placeholder_locs:
        print("<nonplace_location>   = none found in the top 60 locations")

if col["remote"]:
    rem = df[col["remote"]]
    truthy = rem.isin([1, True, "1", "true", "True", "t"]).sum()
    print(f"<pct_remote>          = {100*truthy/len(df):.1f}")
    print(f"<n_remote>            = {fmt(int(truthy))}")
    print(f"<remote_col_values>   = " + "; ".join(
        f"{repr(k)} {fmt(int(v))}" for k, v in rem.value_counts(dropna=False).head(4).items()))

if col["no_degree"]:
    nd = df[col["no_degree"]]
    truthy = nd.isin([1, True, "1", "true", "True", "t"]).sum()
    print(f"<pct_no_degree_mention> = {100*truthy/len(df):.1f}")

print()
print("=" * 70)
print("END OF OUTPUT")
print("=" * 70)
