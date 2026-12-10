---
title: "The (Re)design Toolkit: Finance, Risk and Change Tools for AI Role Redesign"
seo_title: "AI (Re)design Toolkit: Investment Ledger, Risk Check and Change Readiness (Open-Source Excel)"
slug: before-you-finalize-the-plan
date: 2026-12-11
order: 3
summary: "An open-source Excel tool that borrows from finance, risk and change management: a three-year investment ledger at unsubsidized prices, a risk check that tells you the most AI a task can have, and a change readiness check."
seo_description: "Open-source Excel toolkit for any AI job redesign: a three-year investment ledger at unsubsidized prices, a risk and governance check, and a change readiness check, adapted from standard finance, risk and change management practice."
series: "Redesigning Roles: Open-Source Tool"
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

<div class="series"><strong>Open-source tool: the AI (Re)design Toolkit.</strong> <a href="/downloads/AI_Redesign_Toolkit.xlsx">Download it (Excel; also opens in Google Sheets)</a>. A three-year investment ledger at unsubsidized prices, with a worked example, a traffic-light risk check that tells you the most AI a task can have, and a change readiness check. The first tab has the instructions.</div>

Before an AI redesign goes live, it has to answer three questions. What's the all-in investment, at our volume? What happens if, or when, it goes wrong? And can the organization absorb this much change, this fast? Your colleagues in accounting, risk management and HR answer questions like these every day, so partner closely with them.

This page and the open-source workbook adapt two of their standard tools to a role (re)design. The investment ledger is the multi-year view finance uses to weigh any spending decision. The risk check works like the risk matrix a risk team uses to rank organizational risk, applied to a single task. The change readiness check is a short list to work through with HR or your change management lead. A task's balance point is a draft until it holds up under all three. If it doesn't, move it one level closer to the person and run the numbers again.

**A note on rigor.** This is a deliberately simplified version, built for a first pass on one role. Your finance and risk partners may already have, or want, a more rigorous tool: a full business case with payback and net present value, or your enterprise risk register and its scoring method. Where they do, use theirs, and use this to start the conversation.

*Free to use, share and adapt under a [Creative Commons Attribution 4.0 license (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Please credit Atlas Strategies (atlas-strategies.co) and link back to this page.*

## The economics: what's the all-in investment, at our volume?

We know what we invest in people and how long the work takes, so we can do that math. We can price the AI side too, but today's prices are probably subsidized, so do the math at unsubsidized prices. And volume matters: something that happens five times a year rarely pays for an agent; something that happens 500 times a week might.

<div class="check" markdown="1">

**Checklist**

- **Today's investment.** How many times a year does the task happen, how long does it take, and what do you invest in an hour of that person's time, with benefits?
- **Volume.** Is it growing? How alike are the cases? High volume with lots of variation needs more people involved, not fewer.
- **Tools.** Licenses, usage fees and add-ons. Per-seat licenses tend to grow with use.
- **Data cleanup and setup.** People are good with messy, unstructured data; AI is getting better, but it's still not great at it. Count the cleanup, the integrations and the hours spent writing the instructions.
- **Checking the work.** The time a person spends reviewing output at the level you chose. This is the investment most plans leave out.
- **Getting people ready.** Training, and the slower weeks while people learn the new way.
- **The fallback.** What it takes to keep a manual process working for the day the tool is down.
- **Price rise.** Rerun the math with the tool costing 50% more. If the plan only works at today's price, it isn't a plan yet.

</div>

**A worked example (illustrative numbers).** A recruiting coordinator books 300 interviews a year at 20 minutes each, and you invest $40 an hour in their time, with benefits.

<table class="ledger">
<tr><th>Investment ledger</th><th>Now</th><th>Year 1</th><th>Year 2</th><th>Year 3</th></tr>
<tr><td><strong>People:</strong> 100 hours of booking today; 15 hours of checking the work after</td><td>$4,000</td><td>$600</td><td>$600</td><td>$600</td></tr>
<tr><td><strong>AI and tools:</strong> a scheduling tool license</td><td>–</td><td>$1,800</td><td>$1,800</td><td>$1,800</td></tr>
<tr><td><strong>Data cleanup, setup and training</strong> (first year only)</td><td>–</td><td>$920</td><td>–</td><td>–</td></tr>
<tr><td><strong>Total</strong></td><td><strong>$4,000</strong></td><td><strong>$3,320</strong></td><td><strong>$2,400</strong></td><td><strong>$2,400</strong></td></tr>
<tr><td><strong>Freed up to reinvest</strong> (before the workbook's risk adjustment)</td><td>–</td><td>$680</td><td>$1,600</td><td>$1,600</td></tr>
</table>

The freed-up dollars, and the freed-up time behind them, are yours to reinvest: in the backlog, the hard cases, learning, or the people doing the work. [Step 3](/field-notes/find-the-balance-point.html) covers how to decide.

## Risk and governance: what happens if, or when, it goes wrong?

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

This is a simplified checklist, not legal advice. For anything that touches hiring, pay or accommodation decisions, bring in your employment counsel before go-live.

## Change readiness: can the organization absorb this much change, this fast?

A plan can pass on investment and risk and still fail on adoption. Too much change, too quickly, is one of the most common reasons a redesign doesn't stick. It's the Change Readiness tab in the workbook: work through it with your HR or change management partner.

<div class="check" markdown="1">

**Checklist**

- **Other change underway.** How many workflows, systems or reorganizations is the same team absorbing right now?
- **The size of the jump.** Is a task moving one level on the balance, or several at once? Phase the big jumps.
- **Manager capacity.** Do the managers leading the change have the time, the training and the tools?
- **Time to learn.** Is there time to practice the new way before the old way goes away?
- **Voice.** Have the people doing the work shaped the change and tested it?
- **What's in it for them.** Can you say what changes for employees, and what they gain? See [step 1](/field-notes/should-we-use-ai.html).
- **Real adoption.** How will you know people are using the new way, not working around it?

</div>

*Shared at the AI Ready RVA workshop "What a Way to Make a Living: (Re)designing Roles and Identifying Skills in the Age of AI," December 11, 2026.*

<div class="sources" markdown="1">

**Sources:** Gartner (2025), "Over 40% of Agentic AI Projects Will Be Canceled by End of 2027." The investment ledger's risk adjustment follows Forrester's Total Economic Impact methodology; the risk check is adapted from the Government of Canada's Algorithmic Impact Assessment and the NIST AI Risk Management Framework. *Moffatt v. Air Canada*, 2024 BCCRT 149. FAA Safety Alerts for Operators 13002 (2013) and 17007 (2017).

</div>
