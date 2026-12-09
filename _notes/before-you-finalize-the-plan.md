---
title: "The Cost Ledger and Risk Check: Two Bosses Before Any AI Redesign Goes Live"
seo_title: "AI Redesign Cost Ledger and Risk Check (Free Download)"
slug: before-you-finalize-the-plan
date: 2026-12-11
order: 3
summary: "A free Excel tool for the boss fight in any AI redesign: a three-year cost ledger at unsubsidized prices, a risk check that tells you the most AI a task can have, and a plan for testing before go-live."
seo_description: "Free Excel tool: a three-year AI cost ledger at unsubsidized prices, a risk and governance check, and a test plan for any AI job redesign before it goes live."
---

<style>
.series { border-left: 4px solid var(--gold); background: #F7F5F2; padding: 14px 18px; margin: 22px 0 30px; font-size: 15px; line-height: 1.6; }
table { width: 100%; border-collapse: collapse; margin: 18px 0 30px; font-size: 15px; line-height: 1.5; }
th, td { padding: 10px 12px; border-bottom: 1px solid var(--card-border); text-align: left; vertical-align: top; }
th { background: #F7F5F2; color: var(--navy); font-weight: 600; }
.ledger td:not(:first-child), .ledger th:not(:first-child) { text-align: right; white-space: nowrap; }
.check li { margin-bottom: 8px; }
@media (max-width: 600px) { table { font-size: 14px; } th, td { padding: 8px 6px; } }
@media print { header, footer, .cta, nav { display: none !important; } body { background: #fff; } }
.sources, .sources p { font-size: 13px !important; line-height: 1.55 !important; color: #6B6B6B; }
.sources { margin-top: 40px; padding-top: 14px; border-top: 1px solid var(--card-border); }
</style>

<div class="series"><strong>Free tool: the AI Redesign Cost Ledger and Risk Check.</strong> <a href="/downloads/AI_Redesign_Cost_Ledger_and_Risk_Check.xlsx">Download it (Excel; also opens in Google Sheets)</a>. A three-year cost ledger at unsubsidized prices, with a worked example, and a traffic-light risk check that tells you the most AI a task can have.</div>

Every AI redesign ends with a boss fight, and there are two bosses. Economics is the big one everyone sees coming: what's the all-in cost, at our volume? Risk and governance is the little one everyone underestimates until he wrecks the castle: what happens if, or when, it goes wrong?

A task's balance point is a draft until it beats both. If it loses either fight, step it back toward the person and try again. This page is the checklist for each fight, plus how to test before go-live. It's part of [step 3 of the "What a Way to Make a Living" series](/field-notes/find-the-balance-point.html), where you find each task's balance point.

*Free to use and adapt, with credit to Atlas Strategies.*

## Boss one: economics. What's the all-in cost, at our volume?

We know what people cost and how long the work takes, so we can do that math. We know what AI costs too, but today's prices are probably subsidized, so do the math at unsubsidized prices. And volume matters: something that happens five times a year rarely pays for an agent; something that happens 500 times a week might.

<div class="check" markdown="1">

**Checklist**

- **Today's cost.** How many times a year does the task happen, how long does it take, and what does an hour of that person's time cost with benefits?
- **Volume.** Is it growing? How alike are the cases? High volume with lots of variation needs more people involved, not fewer.
- **Tools.** Licenses, usage fees and add-ons. Per-seat licenses tend to grow with use.
- **Data cleanup and setup.** People are good with messy, unstructured data; AI is getting better, but it's still not great at it. Count the cleanup, the integrations and the hours spent writing the instructions.
- **Checking the work.** The time a person spends reviewing output at the level you chose. This is the cost most plans leave out.
- **Getting people ready.** Training, and the slower weeks while people learn the new way.
- **The fallback.** What it costs to keep a manual process working for the day the tool is down.
- **Price rise.** Rerun the math with the tool costing 50% more. If the plan only works at today's price, it isn't a plan yet.

</div>

**A worked example (illustrative numbers).** A recruiting coordinator books 300 interviews a year at 20 minutes each, and an hour of their time costs $40 with benefits.

<table class="ledger">
<tr><th>Cost ledger</th><th>Now</th><th>Year 1</th><th>Year 2</th><th>Year 3</th></tr>
<tr><td><strong>People:</strong> 100 hours of booking today; 15 hours of checking the work after</td><td>$4,000</td><td>$600</td><td>$600</td><td>$600</td></tr>
<tr><td><strong>AI and tools:</strong> a scheduling tool license</td><td>–</td><td>$1,800</td><td>$1,800</td><td>$1,800</td></tr>
<tr><td><strong>Data cleanup, setup and training</strong> (first year only)</td><td>–</td><td>$920</td><td>–</td><td>–</td></tr>
<tr><td><strong>Total</strong></td><td><strong>$4,000</strong></td><td><strong>$3,320</strong></td><td><strong>$2,400</strong></td><td><strong>$2,400</strong></td></tr>
</table>

It pays, but by less than the vendor demo suggests. If the license rises 50% in year 2, the savings shrink from $1,600 to $700. The real win may not be the money at all; it's the 85 hours. Deciding where those hours go is the last stop in [step 3](/field-notes/find-the-balance-point.html).

## Boss two: risk and governance. What happens if, or when, it goes wrong?

Are we compliant? Do we still have the skills in house to fix it? Can we get back up in a day, or an hour? How big is the hit, in reputation and in cash?

<div class="check" markdown="1">

**Checklist**

- **The failure.** What's the worst realistic mistake, who is affected, and how would you find out? If nobody would notice, step back a level.
- **The owner.** Name the person accountable for the output. "The system" is not an answer. A Canadian tribunal held Air Canada responsible for what its chatbot told a customer.
- **Mistakes get caught in time.** Is there a check before the output reaches anyone it could hurt?
- **The audit trail.** Can you show what the tool did and who checked it, months later?
- **Data security.** What employee or candidate data goes into the tool? Where is it stored, for how long, and does the vendor train on it? Has anyone tested it?
- **Pay transparency.** If the task touches job postings or offers, does every Virginia posting keep its pay range? Virginia's requirement took effect July 1, 2026.
- **Disability accommodation.** If a tool screens, schedules or assesses a person, can they ask for an accommodation and reach a human?
- **Fair treatment (EEO).** If the task helps decide who gets hired, promoted or paid what, compare outcomes across groups and keep the records to show it.
- **Explainability.** Could you explain a decision to the person it affected, in plain English?
- **The way back.** Is there a manual backup, and does someone still know how to run it? If nobody does the task anymore, nobody can. The FAA tells airlines to have pilots fly by hand when it's safe for exactly this reason.
- **FLSA.** If the judgment part of a job moved to the AI, re-check whether the job is still exempt.

</div>

This is a checklist, not legal advice. For anything that touches hiring, pay or accommodation decisions, bring in your employment counsel before go-live.

## Then: test before it goes live

1. **Set the bar in advance.** Decide what "good enough" means (accuracy, turnaround, complaints) before you look at results.
2. **Run it alongside the old way.** Do the task both ways for a set number of cases or weeks, and compare the outputs.
3. **Check the exceptions on purpose.** Feed it the unusual cases, not just the easy ones.
4. **Have the named owner sign off,** against the bar from step 1.
5. **Go live, and keep watching.** Review a sample on a schedule, and keep the manual backup ready.

If it doesn't pass, step the task one level closer to the person and test again.

*Shared at the AI Ready RVA workshop "What a Way to Make a Living: (Re)designing Roles and Identifying Skills in the Age of AI," December 11, 2026.*

<div class="sources" markdown="1">

**Sources:** Gartner (2025), "Over 40% of Agentic AI Projects Will Be Canceled by End of 2027." The cost ledger's risk adjustment follows Forrester's Total Economic Impact methodology; the risk check is adapted from the Government of Canada's Algorithmic Impact Assessment and the NIST AI Risk Management Framework. *Moffatt v. Air Canada*, 2024 BCCRT 149. FAA Safety Alerts for Operators 13002 (2013) and 17007 (2017).

</div>
