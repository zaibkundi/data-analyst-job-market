# Project Brief — What Does the Data Analyst Job Market Actually Reward?

**Author:** Muhammad Zaib
**Date:** 20 August 2026


---

## Why I'm writing this

I finished the Google Data Analytics and Advanced Data Analytics certificates, and the question I still couldn't answer at the end of them was the simplest one: *what should I learn next?*

Everyone has an answer. Learn Python. No, learn Power BI. Excel is dead. Excel is all anyone actually uses. Get certified in a cloud platform. The advice is confident, contradictory, and almost never comes with evidence attached. So I stopped asking people and decided to go look at what employers are actually writing in their job postings.

That is this project. I am treating my own career decision as an analytics problem, because it is one: there is a large public record of what the market asks for, and nobody entering the field seems to read it before choosing what to study.

This brief is the contract I'm making with myself before I start. It fixes what I'm asking, what would count as success, and what I already believe — so that four weeks from now I can tell the difference between a real finding and a story I talked myself into.

---

## 1. Business task

Determine which skills an aspiring Data Analyst should learn first, ranked by two independent measures: how frequently employers request them, and how strongly they are associated with higher salaries.

The deliverable has to answer a practical question, not an academic one. Someone with limited time and no budget should be able to look at the output and decide what to open tonight.

---

## 2. Stakeholders and what they need

**Primary: people entering data analytics.** Career changers, students, self-taught analysts. They are choosing between courses right now and they are drowning in advice. What they need is a short ranked answer with the evidence visible behind it, so they can judge it themselves rather than take my word for it.

**Secondary: the people who teach them.** Bootcamps, course designers, and anyone writing a "roadmap to data analytics" post. Their curriculum decisions are frequently based on convention rather than current demand. If my output is credible, it is useful to them directly.

**Third, and I should be honest about it: hiring managers reading my portfolio.** This project is also how I demonstrate that I can take an ambiguous question, get defensible data, and produce something a non-technical person can act on. That audience changes nothing about the analysis, but it does raise the bar on how carefully I document my decisions.

---

## 3. The questions I'm answering

Six questions, fixed. Anything I think of later goes on a future-work list rather than into this project.

| # | Question | Why it earns a place |
|---|---|---|
| **Q1** | Which skills appear most often in Data Analyst postings? | The baseline everything else is measured against. |
| **Q2** | Which skills are associated with the highest salaries? | Common and valuable are not the same thing. Separating them is the point of the whole project. |
| **Q3** | Which skills are most often requested *together*? | This is what turns a ranked list into a learning order. The most actionable question of the six. |
| **Q4** | Do remote roles pay a premium or a penalty? | A live argument that people currently settle with anecdote. |
| **Q5** | How do Analyst, Scientist and Engineer postings differ in required skills? | Tells a beginner where the boundaries between these roles actually sit, rather than where job titles claim they do. |
| **Q6** | Where are the jobs concentrated, and does location still matter? | Adds the geographic dimension, and tests whether "remote changed everything" survives contact with the data. |

Q2 is the question I care most about, and it is the one most likely to produce something counterintuitive. Q1 is well-trodden ground; I expect to confirm what people already say. The value is in the gap between the two.

---

## 4. What success looks like

I'd rather define this now than grade myself generously later.

The project succeeds if every one of the six questions has a chart *and* a written conclusion, because a chart without a stated conclusion is a decoration. It succeeds if at least one finding contradicts what I wrote in §6, since a project that only confirms my assumptions probably means I wasn't testing them. It succeeds if a stranger can open the dashboard and understand the main finding in under two minutes without me standing next to them, which is the only test of data communication that matters. And it succeeds if the whole analysis reruns from the raw file with a single pass through my notebooks, because work I can't reproduce isn't work I can defend.

It has failed if it is beautiful and says nothing.

---

## 5. Scope and limits

**In scope.** One dataset of data-related job postings covering 2023. Postings written in English. Roles grouped under Data Analyst, Data Scientist and Data Engineer. Skills as they are named in the postings themselves.

**Out of scope, deliberately.** Trends across multiple years, since one year of data cannot support a claim about direction of travel. Seniority analysis, because job titles encode level too inconsistently to trust without far more cleaning than this project justifies. Any non-English market. And causal claims of every kind — I can show what appears alongside what, and that is all.

**What I already know is wrong with the data.** Salary is disclosed on only a minority of postings, and the employers who disclose are not a random sample of employers; they skew toward larger firms and toward jurisdictions with pay-transparency laws. That means every salary finding in this project describes *transparent employers*, not the market. I will state that wherever I report a salary figure rather than tucking it into a footnote. Postings also describe what employers *ask for*, which is not the same as what the job requires day to day — a distinction I suspect matters more than most people analysing this kind of data admit.

I would rather publish a narrow claim I can defend than a broad one I can't.

---

## 6. What I expect to find

Written before loading the data, so I can be held to it.

1. **Excel and SQL will lead on frequency, and it won't be close.** My guess is SQL in roughly half of Data Analyst postings and Excel close behind.
2. **The frequency ranking and the salary ranking will not match.** I expect the top-paying skills to be things like cloud platforms, Spark, or specialist tooling that appear in well under 10% of postings — high value, low volume. If Q1 and Q2 produce the same list, my central assumption is wrong and the project's main finding disappears.
3. **Python will beat R clearly on both measures.** I chose Python for this project partly on that assumption, so this is the prediction I have the most stake in and should be most suspicious of.
4. **Remote roles will show *higher* disclosed salaries, and it will be confounded.** My expectation is that remote postings skew toward tech companies and senior levels, so the raw gap will overstate any real remote premium. I'll report the gap and refuse to call it a premium.
5. **Skill pairs will cluster into two recognisable groups:** a reporting cluster around SQL, Excel and a BI tool, and a technical cluster around Python, cloud and pipelines. If that's right, the practical advice is to pick a cluster rather than collect skills at random.
6. **The Analyst and Engineer skill profiles will overlap less than people assume,** and Data Scientist will sit closer to Engineer than to Analyst.

Prediction 3 is the one I most want to be wrong about, since being wrong there would be genuinely useful to me.

---

## How I'll use this document

I'll reread §3 whenever I catch myself building something interesting that answers none of the six questions. I'll come back to §6 at the end of the analysis and mark each prediction as held or broken, and the broken ones become the most interesting section of the final write-up.

If I revise this brief, I'll note what changed and why rather than quietly editing it. The point of writing it down first is lost if I let it drift to match whatever I happen to find.

---

