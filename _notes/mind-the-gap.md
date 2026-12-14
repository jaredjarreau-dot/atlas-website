---
title: "Step 4: Mind the Skills Gap"
seo_title: "AI Job Redesign, Step 4: Mind the Skills Gap and Start the Plan"
slug: mind-the-gap
date: 2026-12-11
order: 4
summary: "Step 4 of 4: connect the redesigned job to people. Map the skills the new job needs, compare them with what your people have today, decide who closes the gap, and answer the four questions."
seo_description: "Map the skills a redesigned job needs, compare them with what your people have, decide who closes the gap, and answer what people and AI should do. Step 4 of 4 of an AI job redesign."
series: "Redesigning Roles: Step 4 of 4"
card_title: "Mind the Skills Gap"
card_summary: "Connect the redesigned job to people: map the skills the new job needs, compare them with what your people have today, decide who closes the gap, and answer the four questions, including how to earn AI adoption."
---

<style>
img { max-width: 100%; height: auto; border-radius: 6px; margin: 14px 0 6px; }
.caption { font-size: 14px; color: #6B6B6B; margin: 0 0 26px; }
.series { border-left: 4px solid var(--gold); background: #F7F5F2; padding: 14px 18px; margin: 22px 0 30px; font-size: 15px; line-height: 1.6; }
.questions { background: #F7F5F2; border-left: 4px solid var(--navy); border-radius: 0 6px 6px 0; padding: 16px 22px; margin: 18px 0 24px; }
.questions ul { list-style: none; margin: 0; padding: 0; counter-reset: q; }
.questions li { counter-increment: q; position: relative; padding: 7px 0 7px 38px; margin: 0; font-size: 17px; font-weight: 600; color: var(--navy); border-bottom: 1px solid #E6E1D8; }
.questions li:last-child { border-bottom: none; }
.questions li::before { content: counter(q); position: absolute; left: 0; top: 7px; width: 24px; height: 24px; border-radius: 50%; background: var(--navy); color: #fff; font-size: 13px; line-height: 24px; text-align: center; }
.questions li p { margin: 0; }
table { width: 100%; border-collapse: collapse; margin: 18px 0 30px; font-size: 15px; line-height: 1.5; }
th, td { padding: 10px 12px; border-bottom: 1px solid var(--card-border); text-align: left; vertical-align: top; }
th { background: #F7F5F2; color: var(--navy); font-weight: 600; }
@media (max-width: 600px) { table { font-size: 14px; } th, td { padding: 8px 6px; } }
.sources, .sources p { font-size: 13px !important; line-height: 1.55 !important; color: #6B6B6B; }
.sources { margin-top: 40px; padding-top: 14px; border-top: 1px solid var(--card-border); }
</style>

<div class="series"><strong>What a Way to Make a Living, a four-part series.</strong><br>
Step 1: <a href="/field-notes/should-we-use-ai.html">Start with a people commitment</a><br>
Step 2: <a href="/field-notes/break-down-the-work.html">Break down the work</a><br>
Step 3: <a href="/field-notes/find-the-balance-point.html">(Re)design the work</a><br>
Step 4: Mind the skills gap (you're here)</div>

In my AI Ready RVA presentation, "What a Way to Make a Living: (Re)designing Roles and Identifying Skills in the Age of AI" (December 11, 2026), we set out to answer four questions:

<div class="questions" markdown="1">

- What should people do?
- What should AI do?
- What does that mean for our workforce plan?
- And how do we earn AI adoption?

</div>

We answered them in four steps, one role at a time.

[Step 3](/field-notes/find-the-balance-point.html) rebuilt the job and made it one worth doing. This is step 4: mind the skills gap. Can the people you have today do the new job? First, map what the new job needs: the demand. Then compare it with what your people have: the supply. Then decide who closes the gap, and answer the four questions.

## Part 1: What the new job needs

Four moves:

### 1. Update the job description

Rewrite the job description around its outputs, the tasks that stayed human and the AI tools the job now uses. Tasks that moved to AI don't leave the job: the person is still accountable for the result. So the description should name the tools and say what the person checks, approves and owns in the work the AI does.

Rewriting it isn't enough on its own. When companies dropped degree requirements from job postings, fewer than 1 in 700 hires actually changed, because hiring habits didn't. The new description has to change how people hire, train and promote, not just what the posting says.

### 2. Agree on a skills language

The key is a common language. Pick a skills taxonomy so everyone across the organization, from managers to HR to the people doing the work, talks about skills the same way. O*NET's is free and open. Lightcast, ESCO in Europe and SFIA for IT roles are other options, and your HR system may have one built in.

Whichever you pick, be consistent. The best taxonomy is the one your managers will actually use.

### 3. Set the proficiency level

The same skill shows up at very different levels. Take writing. O*NET's scale runs from writing down a guest's order (level 2) to an email to staff outlining new directives (level 4) to a novel for publication (level 6). Same skill, three very different jobs, and three very different paychecks.

For each skill, set the level the redesigned job needs. O*NET rates every skill in every occupation by importance and level, which gives you a starting point.

### 4. Map each task to the skills it needs

This is where everything comes together: the redesigned workflow, the new job description, the skills language and the levels. It's also where adoption really begins, because people can only adopt a workflow they have the skills to do. So map each task that stayed human to the skills it requires, with an expert or an AI tool.

I built an open-source prompt for this: the [Skills Gap Prompt](/field-notes/skills-gap-prompt.html). Give it the current job description and the redesigned one. It uses O*NET by default, and you can switch it to your own taxonomy. It returns the top skills for the role, the level the job needs today and after the redesign, and ideas for closing the gap. Check the levels it suggests against the ones you set in move 3.

Take your company's name off the job descriptions, never use employee names, and never put pay data into a tool unless you know exactly where the data goes.

## Part 2: Mind the gap: supply, demand and who closes it

The new job is the demand. Your people are the supply. Comparing the two tells you what to do next: retrain, hire, outsource, or bring in a consultant or temporary help while you build the skills in house.

For example, for the recruiting coordinator:

| Skill | The gap | How to close it |
|---|---|---|
| **Candidate relationships** | None: today's role already uses it | No action |
| **Reviewing AI-sourced slates** | New in the redesigned role | On-the-job practice |
| **Sourcing analytics** | A step up from today | A short course |
| **Manual sourcing, for when the bot fails** | Used less, still needed | Keep it warm |

Before you build the plan, keep these in mind:

- **The prompt compares two jobs, not people.** Your employees are usually more skilled than their job description, especially in skills today's job doesn't use. Go to the people next, through self and manager reviews or a skills inventory. Never paste employee data into a public AI tool.
- **Build from the skills next door.** In a Harvard Business School experiment, people from neighboring roles who used AI nearly matched the experts; people from far-off fields didn't. So look next door first: with AI's help, someone from a neighboring role can often grow into the redesigned job faster than an outside hire.
- **Run a reality check on the balance.** Does the redesign plan from step 3 still hold up now that you can see the skills gap? If the gap is large and the timeline is short, a task may need to sit closer to the person for now.

### (Re)design takes a village

You can't do it alone. Closing the gap, and the redesign behind it, takes the whole team. Build a RACI that works for your organization, or use whatever accountability guide you prefer. Here are a few ideas for the roles and what each one owns:

| Who | Role | What they do |
|---|---|---|
| **Leadership** | Sponsor | Own the people commitment, set the vision, remove roadblocks |
| **Managers** | Lead | Lead their team through the steps and make the calls |
| **Employees** | Shape | Break down the work, test the changes, flag what the description misses |
| **HR** | Facilitate | Train managers on the method and tools; document the outcomes: job descriptions, grades, pay, FLSA status |
| **Partners** | Advise | Finance, IT, Risk, Legal and others |

Your employees know the processes best, and they already have ideas. Giving them a real role in the redesign is how you earn AI adoption.

This is a cycle, not a project. AI keeps changing, so you'll rerun it.

## How much effort should a redesign get?

As big or as small, as rigorous or as quick, as you make it. Ask: will this workflow change again in six months, or in six years? If the change is big and lasting, be deliberate; you might even score it like a point-factor job evaluation. If not, run it through the steps quickly and decide.

Start small. Pick one workflow or one job, break it down, build it back up, identify the skills and put together a plan. Once you've done one, you have momentum. Then the next one, and the next.


## The four questions: my answers, and yours

Here's how I'd answer the four questions we started with. Yours will depend on your organization.

1. **What should people do?** Own the outcomes. Be there, build trust and make the judgment calls.
2. **What should AI do?** The work that passes the decision tree and survives the boss fight. Designed responsibly, AI can have a role in the workflow.
3. **What does it mean for our workforce plan?** You know the skills gap and can build a plan to close it, including where the freed-up time goes and the skills it needs.
4. **How do we earn AI adoption?** Answer WII-FM. Make a people commitment part of your employee value proposition, let managers lead and let employees shape the redesign.

Gallup backs this up: engagement runs 15 points higher where employees say there's a clear AI plan, and 18 points higher with active manager support.

So, how would you answer them for your organization? Try it with one workflow, and I'd love to hear what you find.

## The payoff

AI has the greatest payoff when you redesign the work. When McKinsey looked at 25 practices companies use with AI, redesigning workflows had the biggest effect on whether AI showed up in the bottom line, and only about one in five companies had done it.

It isn't a get-rich-quick scheme. It takes effort and time, and it's a moving target, which makes it hard. But it's totally worth doing.

And if your organization wants to stay fully human, these principles still work: set every task to Practitioner. Designing a compelling job, weighing the investment against the return, managing the risk and getting the process basics right apply to every workflow. They applied in 1980, when Dolly sang about working 9 to 5, and they apply today.

## Want a hand with the first one?

The first redesign is the hardest, because you're learning the method and doing the work at the same time. That's what I do at Atlas Strategies: I work alongside your managers and HR team on the first workflow, from breaking down the work to the new job description, the skills plan and what it means for pay, so your team can run the next ones on its own.

[Schedule a discovery session](https://calendar.app.google/XVKTM5rpDtDagXVy5) or email me at [jared@atlas-strategies.co](mailto:jared@atlas-strategies.co).

*Free to use, share and adapt under a [Creative Commons Attribution 4.0 license (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Please credit Atlas Strategies (atlas-strategies.co) and link back to this page.*

<div class="sources" markdown="1">

**Sources:** Harvard Business School and Burning Glass Institute (2024), "Skills-Based Hiring: The Long Road from Pronouncements to Practice." O*NET OnLine, U.S. Department of Labor: skills with importance and level ratings for every occupation. Vendraminelli, Bojinov et al. (2025), Harvard Business School working paper on generative AI and cross-domain expertise. Gallup (July and Oct. 2026), analyses of AI adoption and employee engagement; associations, not proof of cause. McKinsey (March 2025), "The State of AI: How Organizations Are Rewiring to Capture Value."

</div>
