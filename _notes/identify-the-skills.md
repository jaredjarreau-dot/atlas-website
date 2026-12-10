---
title: "Step 4: Identify the Skills That Stay Human"
seo_title: "AI Job Redesign, Step 4: Identify the Skills That Stay Human"
slug: identify-the-skills
date: 2026-12-11
order: 5
summary: "Step 4 of 5: connect the redesigned job to people. Update the job description, agree on a skills language, set the proficiency each skill needs, then map each human task to skills."
seo_description: "Connect a redesigned job to people: update the job description, agree on a skills taxonomy, map tasks to skills and set proficiency levels. Step 4 of 5 of an AI job redesign."
series: "Redesigning Roles: Step 4 of 5"
card_title: "Identify the Skills That Stay Human"
card_summary: "Connect the redesigned job to people. Update the job description, agree on a skills language, set the proficiency each skill needs, then map each human task to skills."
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

<div class="series"><strong>What a Way to Make a Living, a five-part series.</strong><br>
Step 1: <a href="/field-notes/should-we-use-ai.html">Start with a people commitment</a><br>
Step 2: <a href="/field-notes/break-down-the-work.html">Break down the work</a><br>
Step 3: <a href="/field-notes/find-the-balance-point.html">(Re)design the work</a><br>
Step 4: Identify the skills that stay human (you're here)<br>
Step 5: <a href="/field-notes/mind-the-gap.html">Mind the gap</a></div>

In my AI Ready RVA presentation, "What a Way to Make a Living: (Re)designing Roles and Identifying Skills in the Age of AI" (December 11, 2026), we set out to answer four questions:

<div class="questions" markdown="1">

- What should people do?
- What should AI do?
- What does that mean for our workforce plan?
- And how do we earn AI adoption?

</div>

We answered them in five steps, one role at a time.

[Step 3](/field-notes/find-the-balance-point.html) rebuilt the job and made it one worth doing. This is step 4: identify the skills that stay human.

Here's where the redesign connects to people. Can the people you have today do the new job? That's the start of your workforce plan, and it begins with the skills the work needs. Four moves:

## 1. Update the job description

Rewrite the job description around its outputs, the tasks that stayed human and the AI tools the job now uses. Tasks that moved to AI don't leave the job: the person is still accountable for the result. So the description should name the tools and say what the person checks, approves and owns in the work the AI does.

Rewriting it isn't enough on its own. When companies dropped degree requirements from job postings, fewer than 1 in 700 hires actually changed, because hiring habits didn't. The new description has to change how people hire, train and promote, not just what the posting says.

## 2. Agree on a skills language

The key is a common language. Pick a skills taxonomy so everyone across the organization, from managers to HR to the people doing the work, talks about skills the same way. O*NET's is free and open. Lightcast, ESCO in Europe and SFIA for IT roles are other options, and your HR system may have one built in.

Whichever you pick, be consistent. The best taxonomy is the one your managers will actually use.

## 3. Set the proficiency level

The same skill shows up at very different levels. Take writing. O*NET's scale runs from writing down a guest's order (level 2) to an email to staff outlining new directives (level 4) to a novel for publication (level 6). Same skill, three very different jobs, and three very different paychecks.

For each skill, set the level the redesigned job needs. O*NET rates every skill in every occupation by importance and level, which gives you a starting point.

## 4. Map each task to the skills it needs

This is where everything comes together: the redesigned workflow, the new job description, the skills language and the levels. It's also where adoption really begins, because people can only adopt a workflow they have the skills to do. So map each task that stayed human to the skills it requires, with an expert or an AI tool.

I built an open-source prompt for this: the [Skills Gap Prompt](/field-notes/skills-gap-prompt.html). Give it the current job description and the redesigned one. It uses O*NET by default, and you can switch it to your own taxonomy. It returns the top skills for the role, the level the job needs today and after the redesign, and ideas for closing the gap. Check the levels it suggests against the ones you set in move 3.

## Next

Take your company's name off the job descriptions, never use employee names, and never put pay data into a tool unless you know exactly where the data goes.

You now know what the job needs: the demand side. [Step 5](/field-notes/mind-the-gap.html) compares it with what your people have today, and answers the four questions.

*Free to use, share and adapt under a [Creative Commons Attribution 4.0 license (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Please credit Atlas Strategies (atlas-strategies.co) and link back to this page.*

<div class="sources" markdown="1">

**Sources:** Harvard Business School and Burning Glass Institute (2024), "Skills-Based Hiring: The Long Road from Pronouncements to Practice." O*NET OnLine, U.S. Department of Labor: skills with importance and level ratings for every occupation.

</div>
