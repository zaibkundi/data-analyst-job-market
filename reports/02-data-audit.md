# Data Audit

**Project:** What Does the Data Analyst Job Market Actually Reward?
**Author:** Muhammad Zaib
**Stage:** Process — completed before any analytical query was run
**Companion notebook:** `notebooks/01-first-look.ipynb`
**Date completed:** 25 August 2026

---

## Why this document exists

I wrote this before I ran a single analytical query, and the order was deliberate.

It is easy to load a file, chart the first column that looks interesting, and publish a conclusion that rests on something you never checked. Most of the "what skills do employers want" articles I read while deciding what to learn were built that way, and the contradictions between them are what pushed me into doing this project in the first place. So this document is my record of checking, written while the details were still in front of me.

It is also the part of the project I expect to be asked about. Anyone can produce a bar chart of skill frequencies. Knowing what the underlying column actually contains, and being able to say out loud where the numbers stop being trustworthy, is the harder and more useful skill.

---

## 1. Where the data came from

The dataset is [Data Analyst Job Postings (Pay, Skills, Benefits)](https://www.kaggle.com/datasets/lukebarousse/data-analyst-job-postings-google-search), published by Luke Barousse. It contains **785,741** job postings across **17** columns, collected from job-board search results over **12** months, from **January 2023** to **December 2023**.

Two things about that provenance matter more than the file size.

First, I did not collect this data and cannot verify how it was collected. The scraping method, the search terms used, and the boards covered all shape what ended up in the file, and I have no visibility into any of them. Every finding in this project is therefore a statement about *this collection of postings*, not about the job market as an abstract thing. I have tried to phrase my conclusions that way throughout.

Second, and less obviously: a job posting is an advertisement. It describes what an employer decided to write down while trying to attract applicants. It is not a record of what the job turned out to involve, what the successful candidate actually knew, or what they were eventually paid. Postings inflate requirements, copy language from other postings, and list technologies nobody will touch. This gap between the advertisement and the job is the fundamental limit on everything I can say, and no amount of careful analysis closes it.

---

## 2. What one row represents

One row in the raw file is one job posting.

That sounds obvious enough to skip past, but it is the single fact that decides whether the counts I publish are right or wrong, so I want it stated plainly.

The complication is the skills column. Each posting stores its skills as a list inside one cell — something like `['sql', 'python', 'tableau']` — which is unusable for counting. To count skills I have to expand each posting into one row per skill, which produces a second table with a completely different grain: one row per posting-and-skill pair. The **785,741** postings expand into **3,660,283** posting-skill rows.

Once two tables with different grains exist in the same project, `COUNT(*)` stops having a single meaning. On the postings table it counts jobs. On the expanded table it counts *mentions*, which is a much larger number and almost never what I want. Asking "how many postings mention Python" against the expanded table requires counting distinct postings, not rows.

To make that possible I assigned every posting a stable `job_id` from its row position **before** expanding, so each skill row can be traced back to the posting it came from. Doing this in the wrong order — expanding first, assigning IDs after — would produce IDs that identify skill rows rather than postings, and every join in the project would silently return the wrong thing. I mention it because I nearly made that mistake.

The two tables I carry forward:

| Table | One row is | Rows |
|---|---|---|
| `postings` | one job posting | 785,741 |
| `posting_skills` | one posting-and-skill pair | 3,660,283 |

### How much of this file is actually my subject

The 785,741 postings span **10** role groupings. Data Analyst — the entire subject of this project — accounts for **196,075** of them, or **25.0%** of the file. The three largest groups are Data Analyst (196,075), Data Engineer (186,241), and Data Scientist (172,286).

I want that number visible early, because it is easy to write "785,741 postings" in a project summary and let a reader assume that is the sample behind every finding. It is not. Most of my analysis filters to Data Analyst alone, so **196,075** is the honest figure to quote, and the larger number only describes the file I started from.

The other role groups still earn their place. The comparison I set out in the brief — how Analyst, Scientist and Engineer roles differ — depends on those groups being large enough to compare, and they are: 196,075, 186,241 and 172,286 postings respectively, together more than 70% of the file. Beyond the three main ones the groups thin out quickly (down to Cloud Engineer at 12,331), so I confine that comparison to the three.

Among postings that list skills at all, the average is **5.5** skills per posting, ranging from **1** to **53**. That average is worth knowing before interpreting any co-occurrence finding: if postings typically list only a handful of skills, then two skills appearing together is a stronger signal than it would be in a file where every posting lists twenty. A posting listing 53 skills is almost certainly a keyword-stuffed listing rather than a genuine requirement — I'll keep an eye on outliers like that when I get to Q3.

---

## 3. What is missing

| Column | Missing | Share |
|---|---|---|
| `salary_hour_avg` | 775,079 | 98.6% |
| `salary_year_avg` | 763,738 | 97.2% |
| `salary_rate` | 752,674 | 95.8% |
| `job_skills` | 117,037 | 14.9% |
| `job_type_skills` | 117,037 | 14.9% |
| `job_schedule_type` | 12,667 | 1.6% |
| `job_location` | 1,045 | 0.1% |
| `job_country` | 49 | 0.0% |
| `company_name` | 18 | 0.0% |
| `job_via` | 8 | 0.0% |
| `job_title` | 1 | 0.0% |
| `job_title_short` | 0 | 0.0% |
| `job_work_from_home` | 0 | 0.0% |
| `search_location` | 0 | 0.0% |
| `job_posted_date` | 0 | 0.0% |
| `job_no_degree_mention` | 0 | 0.0% |
| `job_health_insurance` | 0 | 0.0% |

Most columns are complete. One is not, and it happens to be the one everybody cares about.

**Salary is absent from 97.2% of postings.** Only **22,003** postings state a yearly figure at all. This is the most important sentence in this document, and it constrains the project more than anything else in it.

The problem is not the volume of missing data — 22,003 postings is plenty to compute an average from. The problem is that the missingness is not random. Employers who publish salary ranges differ systematically from those who do not: they are more often in jurisdictions with pay-transparency laws, more often larger organisations with formal salary bands, more often in sectors where competition for candidates forces disclosure. Public-sector and heavily-regulated employers disclose far more than small private firms.

So any average I compute describes **the employers who chose to disclose**, which is a different and probably better-paying population than the market as a whole. I cannot correct for this. There is no way to recover a number an employer declined to publish, and no weighting scheme fixes a bias whose direction I can only guess at.

What I can do is label it honestly. Every salary figure in this project is reported alongside how many postings it rests on and what share of the relevant group disclosed. Where I write about pay I have tried to say "advertised salary among employers who disclose" rather than the shorter and more misleading "salary." It makes for clumsier sentences and I have kept it anyway.

The skills column is missing on **14.9%** of postings (**117,037** rows). These are postings whose text the scraper could not extract skills from. They stay in the `postings` table, because a posting with no listed skills is still a job that exists and still counts toward market size. They simply contribute nothing to the expanded table. This means the denominator for any skill percentage is postings *that list at least one skill*, not all postings — a distinction I have stated everywhere I report a skill share, because getting it wrong inflates every figure.

---

## 4. What is implausible

Missing data announces itself. Wrong data does not, which makes this section the one that took the longest — even though, in this particular file, what I found was reassuring rather than alarming.

Taken at face value, the salary column reports a minimum of **15,000** and a maximum of **960,000**, giving a mean of **123,286** and a median of **115,000**. I expected the low end to be full of hourly rates mistakenly parsed as annual salaries, the way the roadmap warns about — but when I actually checked, only **2** postings fall below 20,000. That is not the widespread contamination I was braced for.

Part of the explanation shows up in `salary_rate`, which records what kind of figure each disclosed value actually is: **year (22,004), hour (10,662), month (382), week (10), day (9)**. The dataset appears to already separate `salary_year_avg` from `salary_hour_avg` into different columns rather than mixing them in one — which is better data hygiene than I assumed going in. I'm noting that I assumed a problem that mostly wasn't there, because being wrong about your own data is worth writing down, not quietly editing out.

At the top end, **7** postings report a salary above 500,000, topping out at 960,000. A handful of genuine executive or highly specialised postings could plausibly sit there, but a single value of that size can still drag an average further than a hundred ordinary postings pull it back, so I kept the guard.

I settled on treating only salaries between **20,000 and 500,000** as usable. Both ends are judgement calls and I want them on the record rather than buried in code. The floor sits above any plausible hourly rate and below any plausible full-time annual salary in the markets this data covers. The ceiling is generous enough to keep real senior compensation while excluding figures that are clearly artefacts. Applying it leaves **21,994** usable salaries — **2.8%** of all postings.

The effect is not the dramatic correction I expected:

| | Mean | Median |
|---|---|---|
| Raw column | 123,286 | 115,000 |
| After the 20k–500k guard | 123,122 | 115,000 |

Only 9 rows total were excluded by the guard (2 below the floor, 7 above the ceiling), out of 22,003 disclosed salaries — so the mean moves by less than 200 dollars and the median doesn't move at all. I am keeping the guard anyway, because the reasoning behind it is sound regardless of how much it changes the output this time, and because a future refresh of this dataset (or a switch to Option B) might not be this clean. A step that turns out to do very little is still worth documenting — it tells the reader I checked, rather than that I got lucky.

I also record both mean and median throughout, because the gap between them is informative. Here it is **8,122**, which is a normal amount of right-skew for a salary distribution — a small number of high-paying postings pull the mean above the median, as they always do with pay data. Where that gap is unusually wide for a particular skill later on, it will tell me a few unusually high postings are inflating that skill's reputation rather than a genuinely higher typical salary.

---

## 5. What is inconsistent

**Skill names turned out not to vary in capitalisation — worth stating, since I expected them to.** The expanded table contains **252** distinct skill strings, and normalising to trimmed lowercase still leaves **252** — **zero** casing collisions. The dataset apparently ships with skills already normalised (likely lowercase from whatever extraction pipeline produced it). I'm keeping the `.str.strip().str.lower()` step in my cleaning notebook regardless, because it costs nothing and protects against exactly this kind of assumption being wrong on a future data refresh — but I want to be honest that in this specific file it changed nothing.

**Some locations are not places.** The location column has **17,217** distinct values, and the single most frequent value is **"Anywhere," appearing 69,552 times** — more than any actual city. "United States" itself also appears as a location value 7,454 times, which is a country standing in for a location field. These encode "fully remote" or "unspecified within a country" rather than any real geography. Mapping them onto a map would put a large share of the dataset in a place that does not exist. I keep these rows — they are real postings — but exclude them from anything geographic and report them separately as their own category.

**The remote flag is stored as a boolean, not the integer I expected.** Its values are **False (716,189) and True (69,552)** — which matches the 69,552 "Anywhere" locations almost exactly, a good internal consistency check that the flag means what I think it means. In SQLite this will be stored and should be tested as `0`/`1`, since SQLite has no native boolean type — worth knowing before writing the query, not after.

**Duplicates are present but rare.** **101** rows are exact duplicates across every column. Matching on title, company, location and date instead flags **844** rows, **0.1%** of the file. I removed only the exact duplicates. The looser key produces false positives — a company genuinely advertising two openings for the same role on the same day is not a duplicate — and at a tenth of a percent of the file, the risk of deleting real postings outweighs any distortion from keeping them.

**The final month is not the dramatic cliff I expected either.** Postings per month have a median of **63,930**. December 2023, the last month in the file, holds **56,303** — noticeably below the median, but not a collapse, and not even the lowest month in the year: May 2023 is thinner still, at 52,104. Monthly volume in this dataset simply varies, and December doesn't look like a truncated collection period so much as an ordinary lower month. I don't think this needs a warning annotation on time-based charts the way I originally assumed — but I'll keep an eye on it once I actually plot the monthly trend in Week 3, since a chart can reveal a pattern a table of two numbers can hide.

---

## 6. Decisions I made, and why

Everything I changed, in one place, so the reasoning is auditable rather than hidden in notebook cells.

| Decision | Reasoning | Effect |
|---|---|---|
| Kept `data/raw/` unmodified and read-only | The raw download is the only thing I cannot reproduce. All cleaning happens in code, so any step can be re-run or reversed | Nothing destructive is possible |
| Assigned `job_id` from row position before expanding skills | Gives every posting a stable identifier so skill rows can be traced back to their posting | Makes correct counting possible |
| Treat salaries outside 20,000–500,000 as unusable | Excludes hourly rates recorded as annual figures and parse errors — though in this file only 9 of 22,003 disclosed salaries were affected | 21,994 usable salaries retained |
| Guard salary inside the aggregate, never in a `WHERE` clause | Filtering in `WHERE` drops undisclosed-salary postings before counting, which would corrupt every posting count in the same query | Counts stay honest while averages stay clean |
| Normalised skills to trimmed lowercase anyway | Zero casing collisions existed in this file, but the source data could change on a refresh | 252 distinct skills, unchanged by the step |
| Removed exact duplicate rows only | The looser matching key risks false positives on legitimate repeat postings | 101 rows removed |
| Kept postings with no listed skills in `postings` | A posting with no extracted skills is still a job that exists | Market-size counts stay complete |
| Report both mean and median for every salary figure | Salary distributions are right-skewed; the gap between them is itself worth watching per skill | Mean and median differ by 8,122 overall |
| Excluded non-place locations from geographic analysis, reported separately | "Anywhere" (69,552) and "United States" (7,454) encode remote work or country-level vagueness, not a city | Geography is not silently wrong |
| Checked, but did not flag, the final month on time charts | December (56,303) is below median but not the year's lowest month (May, 52,104) — no strong evidence of a truncated cutoff | Will revisit once the monthly trend is actually plotted |

---

## 7. What I chose not to fix

Restraint took more thought than the cleaning did.

**Job titles.** The dataset groups titles into a small number of standard roles, and those groupings are imperfect — "Data Analyst" covers a wide range of seniority and actual day-to-day work (the file also separates out "Senior Data Analyst" as its own category, 29,216 postings, which I am treating as a distinct group rather than folding in). I could have built my own classifier from the raw title text. I did not, because my rules would be no less arbitrary than the dataset's and would be undocumented on top of that. I use the existing grouping and treat it as a stated limitation instead of pretending to have solved it.

**Currency and cost of living.** Salaries span **160** countries and are not adjusted for either. Adjusting properly needs exchange rates for the right dates and a defensible cost-of-living index, and doing it badly is worse than not doing it. I keep the comparison within one country wherever I discuss pay, and say so — which in practice means most of my salary discussion centres on the United States, since it alone accounts for over a quarter of postings.

**The long geographic tail.** **57** countries have fewer than 100 postings. Rather than merging them into an "Other" bucket that invites reading, I apply a minimum threshold and state that the list shown is not exhaustive.

**Skill synonyms beyond capitalisation.** Whether `power bi` and `powerbi` should merge is a real question, and one I have deliberately left alone for now. Fixing capitalisation was mechanical and turned out to be unnecessary in this file anyway. Deciding that two differently-named tools are the same tool is an editorial judgement that changes results, and I would rather report the data as collected than quietly reshape it — though I will inspect the top skill values by hand in the cleaning notebook and note any genuine variant spellings I actually find (as opposed to ones I assumed would be there).

---

## 8. What this data cannot tell anyone

Stated plainly, because the temptation to overreach is strongest at the end of a project.

It cannot say what the job market *is*, only what one scraped collection of postings contained during 12 months of 2023.

It cannot say what people are paid. It can say what a self-selected **2.8%** of employers advertised.

It cannot say what skills people actually use at work, only what employers wrote in advertisements.

It cannot establish that any skill causes higher pay. Skills that appear alongside high salaries may simply appear alongside senior roles, large employers, or expensive cities. This dataset has no seniority field, so I cannot hold any of that constant. Where I report a pay gap I describe it as an association and name the likely confounders.

It cannot support a claim about direction of travel. One year of data describes a year. Extending it into a forecast would be the least defensible thing I could do with it.

It is weighted toward English-language boards and toward the United States, which alone accounts for **26.3%** of postings. Findings apply least well to the markets furthest from that centre — including, I should note, my own.

---

## 9. Is the data fit for purpose?

Yes, for the questions I set out in the project brief, and with the limits above attached to the specific findings they affect.

Skill frequency and skill co-occurrence rest on a column that is **85.1%** complete across **785,741** postings. Those findings are solid, and they are the ones I care most about, because "what should I learn, and in what combination" is the question that started this project.

Salary findings rest on **21,994** disclosed and plausible figures — enough to be stable, not enough to be representative. I report them with their sample sizes visible and their bias stated, and I have kept them secondary to the frequency work rather than leading with them.

Geographic findings are usable within the largest market and unreliable in the tail, so I confine them to the former.

The honest summary is that this data can tell someone what employers were asking for and roughly what the transparent ones were offering. That is enough to answer the questions I asked. It is not enough to answer the ones I did not, and the point of writing this down before starting the analysis was to know the difference while I still had the chance to choose.

A smaller point worth recording: two of my assumptions going in — that the salary column would be full of misplaced hourly rates, and that skill names would need real de-duplication — turned out to be wrong for this file. I'd rather have that on the record than quietly rewrite this document as if I'd known that from the start.

---

*Numbers in this document were produced by running `notebooks/01-first-look.ipynb` followed by `reports/audit_numbers.py` against the raw download on 25 August 2026. The cleaning decisions recorded here are implemented in `notebooks/02-cleaning.ipynb` and relied upon by every query in `sql/`.*
