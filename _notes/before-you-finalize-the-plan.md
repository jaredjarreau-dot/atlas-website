---
title: "Before You Finalize the Plan: Beat the Two Bosses, Then Redesign the Day"
seo_title: "AI Job Redesign: All-In Cost, Risk, and Where the Time Goes"
slug: before-you-finalize-the-plan
date: 2026-12-11
order: 3
summary: "Part 3 of 3: the two bosses every AI redesign has to beat (the all-in cost and what happens when it goes wrong), how to test before go-live, and how to redesign the day so the freed-up time isn't lost."
seo_description: "Before an AI job redesign goes live: check the all-in cost and the risk, test it, then redesign the day so the time AI frees up isn't lost. Part 3 of 3."
---

<style>
.series { border-left: 4px solid var(--gold); background: #F7F5F2; padding: 14px 18px; margin: 22px 0 30px; font-size: 15px; line-height: 1.6; }
table { width: 100%; border-collapse: collapse; margin: 18px 0 30px; font-size: 15px; line-height: 1.5; }
th, td { padding: 10px 12px; border-bottom: 1px solid var(--card-border); text-align: left; vertical-align: top; }
th { background: #F7F5F2; color: var(--navy); font-weight: 600; }
.ledger td:last-child, .ledger th:last-child { text-align: right; white-space: nowrap; }
.check li { margin-bottom: 8px; }
@media (max-width: 600px) { table { font-size: 14px; } th, td { padding: 8px 6px; } }
@media print { header, footer, .cta, nav { display: none !important; } body { background: #fff; } }
</style>

<div class="series"><strong>Find the Balance Point, a three-part series.</strong><br>
Part 1: <a href="/field-notes/should-we-use-ai.html">"Should we use AI?" is an incomplete question</a><br>
Part 2: <a href="/field-notes/find-the-balance-point.html">Find the balance point, one task at a time</a><br>
Part 3: Before you finalize the plan (you're here)</div>

<div class="series"><strong>Free tool: the AI Redesign Cost Ledger and Risk Check.</strong> <a href="/downloads/AI_Redesign_Cost_Ledger_and_Risk_Check.xlsx">Download it (Excel; also opens in Google Sheets)</a>. A three-year cost ledger at unsubsidized prices, with a worked example, and a traffic-light risk check that tells you the most AI a task can have. Free to use and adapt, with credit to Atlas Strategies.</div>

[Part 2](/field-notes/find-the-balance-point.html) gave every task a balance point. Every good game ends with a boss fight, and this one has two bosses: economics, the big one everyone sees coming, and risk and governance, the little one everyone underestimates until he wrecks the castle. If a task loses either fight, revisit its balance point.

## Boss one: economics. What's the all-in cost, at our volume?

This is cold, hard cash. We know what people cost and how long the work takes, so we can do that math. We know what AI costs too, but today's prices are probably subsidized, so do the math at unsubsidized prices. And volume matters: something that happens five times a year rarely pays for an agent; something that happens 500 times a week might.

<div class="check" markdown="1">

**Checklist**

- **Today's cost.** How many times a year does the task happen, how long does it take, and what does an hour of that person's time cost with benefits?
- **Volume.** Is it growing? How alike are the cases? High volume with lots of variation needs more people involved, not fewer.
- **Tools.** Licenses, usage fees and add-ons. Per-seat licenses tend to grow with use.
- **Data cleanup and setup.** People are good with messy, unstructured data. AI is getting better, but it's still not great at it. Count the cleanup, the integrations and the hours spent writing the instructions.
- **Checking the work.** The time a person spends reviewing output at the level you chose. This is the cost most plans leave out.
- **Getting people ready.** Training, and the slower weeks while people learn the new way.
- **The fallback.** What it costs to keep a manual process working for the day the tool is down.
- **Price rise.** Rerun the math with the tool costing 50% more. If the plan only works at today's price, it isn't a plan yet.

</div>

**A worked example (illustrative numbers).** A coordinator books 300 interviews a year at 20 minutes each, and an hour of their time costs $40 with benefits.

<table class="ledger">
<tr><th>Cost ledger</th><th>Now</th><th>Year 1</th><th>Year 2</th><th>Year 3</th></tr>
<tr><td><strong>People:</strong> 100 hours of booking today; 15 hours of checking the work after</td><td>$4,000</td><td>$600</td><td>$600</td><td>$600</td></tr>
<tr><td><strong>AI and tools:</strong> scheduling tool license</td><td>–</td><td>$1,800</td><td>$1,800</td><td>$1,800</td></tr>
<tr><td><strong>Data cleanup, setup and training</strong> (first year only)</td><td>–</td><td>$920</td><td>–</td><td>–</td></tr>
<tr><td><strong>Total</strong></td><td><strong>$4,000</strong></td><td><strong>$3,320</strong></td><td><strong>$2,400</strong></td><td><strong>$2,400</strong></td></tr>
</table>

It pays, but by less than the vendor demo suggests, and if the license rises 50% in year 2, the savings shrink from $1,600 to $700. The real win here may not be the money; it's the 85 hours. Where those hours go is the second half of this post.

## Boss two: risk and governance. What happens if, or when, it goes wrong?

Are we compliant? Do we still have the skills in house to fix it? Can we get back up in a day, or an hour? How big is the hit, in reputation and in cash? That's your risk assessment.

<div class="check" markdown="1">

**Checklist**

- **The failure.** What's the worst realistic mistake, who is affected, and how would you find out? If nobody would notice, step back a level.
- **The owner.** Name the person accountable for the output. "The system" is not an answer. A Canadian tribunal held Air Canada responsible for what its chatbot told a customer.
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

## Test before it goes live

Don't flip the switch on a new balance point:

1. **Set the bar in advance.** Decide what "good enough" means (accuracy, turnaround, complaints) before you look at results.
2. **Run it alongside the old way.** Do the task both ways for a set number of cases or weeks, and compare the outputs.
3. **Check the exceptions on purpose.** Feed it the unusual cases, not just the easy ones.
4. **Have the named owner sign off,** against the bar from step 1.
5. **Go live, and keep watching.** Review a sample on a schedule, and keep the manual backup ready.

If it doesn't pass, step the task one level closer to the person and test again.

## A day in the life, redesigned

You've balanced the tasks and beaten the bosses. This next part decides whether you gain anything at all.

In Asana's survey of knowledge workers, 58% of the day goes to work about work: email, meetings, approvals, status updates. A third goes to the skilled work people were hired for, and under 10% to strategy.

Remember Ford and electricity from Part 1? When factories got electricity, most just swapped the big steam engine for a big electric motor and kept the same floor plan. Productivity barely moved for decades. Ford redesigned instead: motors on groups of machines, then on each machine, so every tool could sit where the work needed it, in the order the work happens. That redesign helped make the moving assembly line possible.

AI is the same. Swap it in and the day doesn't change. Redesign the work and it does. Three basics:

1. **Find where the work waits.** AI can draft the offer letter in five minutes, but if it still needs three signatures and waits for Tuesday's comp meeting, you saved five minutes, not two weeks. Approve by exception: inside the pre-approved range, it goes straight through. Same for meetings: if a meeting exists to share status, maybe a summary replaces it. Keep meetings for decisions and relationships.
2. **Don't automate a mess.** You did most of this with the tree, by cutting tasks that don't add value. Do the same with the steps between them before you add AI, or you just get the mess faster.
3. **Limit AI slop.** AI makes output cheap, so we get more of it. Ask a question, get back 100 pages. Nobody reads it, so it gets summarized, and soon we're reading summaries of summaries. In one 2025 survey, 40% of U.S. desk workers had received this kind of "workslop" in the past month, and each piece took about two hours to deal with. Set rules up front for what AI output should look like, ask for less, and remember that the sender owns what they send.

Then decide what fills the freed-up time: the backlog, the hard cases and exceptions, reviewing and owning the AI's output, customers and colleagues, learning and coaching, even time off. Check the result against what makes a job worth doing from Part 2.

**Be intentional about what goes back into the job, or the inbox will decide for you.**

## Steps 4 and 5: the skills, and the gap

Once the job is rebuilt, connect it to people. Can the people you have today do the new job? That's your workforce plan.

- **Update the job description** around its outputs and the tasks that stayed human. Rewriting the posting isn't enough on its own: when companies dropped degree requirements, fewer than 1 in 700 hires actually changed, because hiring habits didn't.
- **Agree on a skills taxonomy** so everyone talks about skills the same way. O*NET's is free; Lightcast and ESCO are other options. Whichever you pick, be consistent.
- **Map each task to the skills it needs.** The free [Skills Gap Prompt](/field-notes/skills-gap-prompt.html) compares the current and redesigned job descriptions and does a first pass.
- **Set a proficiency level for each skill.** Taking an order at a drive-thru and arguing before the Supreme Court both use communication, at very different levels.
- **Mind the gap.** The new job is the demand; your people are the supply. The gap tells you whether to retrain, hire, outsource or bring in temporary help while you build the skills in house. The prompt compares jobs, not people: your employees are usually more skilled than their job description, so confirm with them and their managers.

## So, what should people do, and what should AI do?

Back to the questions from Part 1:

1. **What should people do?** Own the outcomes. Be there, build trust and make the judgment calls.
2. **What should AI do?** The work that passes the decision tree and survives the boss fight.
3. **What does it mean for our workforce plan?** You know the skills gap and can build a plan to close it, including where the freed-up time goes.
4. **How do we earn the adoption?** Answer WII-FM. Make a people commitment part of your employee value proposition, let managers lead and let employees shape the redesign. HR doesn't redesign the jobs; HR makes sure the redesign is well managed and gives managers the tools.

When McKinsey looked at 25 practices companies use with AI, redesigning workflows had the biggest effect on whether AI showed up in the bottom line, and only about one in five companies had done it. It isn't quick, and it's a moving target. But hard things are usually worth doing, and if your organization chooses to stay fully human, the same principles still apply: set every task to Practitioner and keep going.

*Shared at the AI Ready RVA workshop "What a Way to Make a Living: (Re)designing Roles and Identifying Skills in the Age of AI," December 11, 2026.*

## Sources

Gartner (2025), "Over 40% of Agentic AI Projects Will Be Canceled by End of 2027." The cost ledger's risk adjustment follows Forrester's Total Economic Impact methodology; the risk check is adapted from the Government of Canada's Algorithmic Impact Assessment and the NIST AI Risk Management Framework. *Moffatt v. Air Canada*, 2024 BCCRT 149. FAA Safety Alerts for Operators 13002 (2013) and 17007 (2017). Asana, Anatomy of Work Index (2022). Paul David (1990), "The Dynamo and the Computer," *American Economic Review*. Stanford Social Media Lab and BetterUp Labs, "AI-Generated 'Workslop' Is Destroying Productivity," *Harvard Business Review* (Sept. 2025). Harvard Business School and Burning Glass Institute (2024), "Skills-Based Hiring: The Long Road from Pronouncements to Practice." O*NET OnLine, U.S. Department of Labor. McKinsey (March 2025), "The State of AI." The six levels in Part 2 adapt Feng, McDonald & Zhang's ["Levels of Autonomy for AI Agents"](https://arxiv.org/abs/2506.12469) (2025).
