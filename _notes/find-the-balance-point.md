---
title: "Find the Balance Point: How Much AI Each Task Should Get"
seo_title: "Find the Human-AI Balance Point, Task by Task"
slug: find-the-balance-point
date: 2026-12-11
order: 4
summary: "Part 2 of 3: what makes a job worth doing, six levels of human-AI balance, and a decision tree for how much AI each task should get."
seo_description: "What makes a job worth doing, six levels of human-AI balance, and a decision tree for how much AI each task in a job should get. Part 2 of 3."
---

<style>
img { max-width: 100%; height: auto; border-radius: 6px; margin: 14px 0 6px; }
.caption { font-size: 14px; color: #6B6B6B; margin: 0 0 26px; }
.series { border-left: 4px solid var(--gold); background: #F7F5F2; padding: 14px 18px; margin: 22px 0 30px; font-size: 15px; line-height: 1.6; }
table { width: 100%; border-collapse: collapse; margin: 18px 0 30px; font-size: 15px; line-height: 1.5; }
th, td { padding: 10px 12px; border-bottom: 1px solid var(--card-border); text-align: left; vertical-align: top; }
th { background: #F7F5F2; color: var(--navy); font-weight: 600; }
@media (max-width: 600px) { table { font-size: 14px; } th, td { padding: 8px 6px; } }
</style>

<div class="series"><strong>Find the Balance Point, a three-part series.</strong><br>
Part 1: <a href="/field-notes/should-we-use-ai.html">"Should we use AI?" is an incomplete question</a><br>
Part 2: Find the balance point, one task at a time (you're here)<br>
Part 3: <a href="/field-notes/before-you-finalize-the-plan.html">Before you finalize the plan</a></div>

[Part 1](/field-notes/should-we-use-ai.html) started with a people commitment and broke one workflow into outputs, inputs and today's tasks. This part is step 3: rebuilding the work. Before deciding where AI fits, get back to basics.

## Back to basics: what makes a job worth doing?

About 50 years of work design research boils down to six things that make a job compelling, the kind someone wants to do and stays engaged in. Use them as design criteria for everything that follows.

| What makes it worth doing | AI used irresponsibly | AI used responsibly |
|---|---|---|
| **Variety:** different kinds of work, not the same thing all day | People only review bot output all day | The bot takes the mundane; people get the interesting cases |
| **Ownership:** owning a result that matters to someone | The bot owns the process; the work disappears behind it | The person owns the outcome and takes the cases that need them |
| **Agency:** having a say in how the work gets done | The algorithm sets the pace and the script | The person sets the rules the AI follows |
| **Mastery:** growing your skills | Skills fade, and nobody can do the work when the bot breaks | AI as a coach; skills stay sharp |
| **Connection:** working with other people | Talking to bots instead of with colleagues | More time with customers and teammates |
| **Workload:** challenge without burnout | Expecting the judgment-heavy work to scale like the easy work did | A healthy cap on the hard cases, with room for a life outside work |

That last row deserves a closer look. If AI clears half the queue, people can't simply take on twice the hard cases. Thinking work doesn't scale in a straight line, and that's where exhaustion comes from.

AI can raise performance and still create a worse job. In a 2025 study, people who worked with AI help did better on the task, but when they went back to working alone, their motivation dropped and boredom rose. Only design can make the work worth doing.

## AI isn't just a bot. It's a balance.

![Six levels from Observer, where AI runs on its own, to Practitioner, where the person does the work](/images/balance-point/balance-point-levels.jpg)
<p class="caption">As you move right, AI's share shrinks and the person's share grows. Every level has something to watch for.</p>

The scale is adapted from University of Washington research on how much autonomy to give an AI agent, defined by the role the person plays. I added a sixth level: no AI at all.

| Level | The person's role | Watch for |
|---|---|---|
| **Observer** | AI runs on its own. The person monitors results, audits and owns the fallback. | Fading skills: keep a manual backup |
| **Approver** | AI does the work and brings the person in only for risky or agreed-in-advance situations. | Exceptions nobody listed |
| **Consultant** | AI takes the lead and checks in for expertise and preferences along the way. | Leading questions |
| **Collaborator** | The person and AI plan and do the work together. AI drafts; the person shapes it and signs off. | Rubber-stamping |
| **Operator** | The person directs every step and makes every call. AI acts when asked: research, prep, a first look. | Doing it by hand out of habit |
| **Practitioner** | The person does the work start to finish. Presence, trust and judgment are the job. | Holding on to tasks AI could safely do |

Stanford researchers asked 1,500 workers in 104 occupations how much AI they actually want in their work. In almost half the occupations, the top answer was an equal partnership: the middle of this scale, not the edges.

Whatever level you pick, the accountability doesn't move. Someone still owns the work.

## Let AI propose the route

In 2016, Google DeepMind's AlphaGo played world champion Lee Sedol at Go. In game two, AlphaGo played Move 37, a move it estimated a human expert would make about once in 10,000 tries. It went against centuries of conventional teaching, and it won the game. Two games later, Lee Sedol answered with Move 78, a move AlphaGo gave the same odds, and won that game. Since AI arrived, human Go players have made better and more original moves.

Your workflow isn't Go. Go has a clear goal, fixed rules and millions of practice games, which is why a person still judges the route. But the lesson carries: give your AI tool only the inputs and the output, tell it to ignore how you do the work today, and ask it to design the route. It may come back with something against conventional wisdom. That's the point: take it and get more creative.

The free [Workflow Redesign Prompt](/field-notes/workflow-redesign-prompt.html) does exactly this. Then, with a proposed workflow next to today's, run each task in the new one through the tree.

## Find the balance point: the first yes is the stop

![Decision tree: start by asking if the task adds value, then five yes-or-no questions that stop at a level](/images/balance-point/balance-point-tree.jpg)
<p class="caption">Start with AI running the task alone, then add the person back one level at a time. Stop at the first yes.</p>

**Start: does this task add value to the output?** If not, cut it, unless there's a compliance or regulatory reason it has to stay. Michael Hammer said it in 1990: "Don't automate, obliterate."

Then walk the questions in order. The first yes is the stop. If nothing passes, the task stays with the person.

| # | Question | If yes, stop at |
|---|---|---|
| 1 | If AI did this alone, would a mistake stay contained and get caught, with no one stepping in? | **Observer**: AI runs it; a person monitors |
| 2 | Can you list in advance the cases a person must handle? | **Approver**: AI does it; a person handles the exceptions |
| 3 | Does it need a person's know-how only at key moments? | **Consultant**: AI leads and checks in |
| 4 | Does a person need to shape it all the way through? | **Collaborator**: you plan and do it together |
| 5 | Can AI help, even if only when asked? | **Operator**: AI acts when asked |
| | No to all | **Practitioner**: the person does it |

Question 1 is where Air Canada got caught. In 2024, its website chatbot promised a customer a bereavement refund the policy didn't allow. Air Canada argued it wasn't responsible for what its chatbot said. The tribunal disagreed. That task wasn't ready for Observer; it needed to sit further along the scale.

The order matters. Starting from full autonomy and adding the person back forces you to name *why* a person is needed. Starting from "a person does it" and adding AI tends to stop wherever feels comfortable.

## One workflow, five balance points

Here's the tree applied to the recruiting coordinator's sourcing work. These are illustrations, not recommendations. Your answers depend on your tools, your volume and your risk.

| Task | Balance point |
|---|---|
| **Scheduling interviews** | Approver: AI books them; a person handles the exceptions |
| **Searching the applicant tracking system** | Consultant: AI leads the search and checks in on what "qualified" means |
| **The posting and candidate outreach** | Collaborator: AI drafts; the person shapes it and signs off |
| **The first call with a candidate** | Operator: the person runs it; AI preps when asked |
| **Career days** | Practitioner: being there is the point |

And if the team isn't ready for any of it? Then every task stops at Operator for now, and the fix is back in step 1, the people commitment, not automating around them.

*Try it:* take the workflow you broke down in Part 1. Have AI propose a new route, then run each task through the tree.

## What's next

A balance point is a draft until it survives the boss fight: the all-in cost and what happens when it goes wrong. Then comes the part that decides whether you gain anything at all: redesigning the day. That's [Part 3: Before you finalize the plan](/field-notes/before-you-finalize-the-plan.html).

## Sources

Hackman & Oldham (1976, 1980), the Job Characteristics Model; Humphrey, Nahrgang & Morgeson (2007), a meta-analysis of 259 studies, *Journal of Applied Psychology*; Parker's SMART work design. Wu et al. (2025), "Human-generative AI collaboration enhances task performance but undermines intrinsic motivation," *Scientific Reports*. The six levels adapt Kevin Feng, David McDonald and Amy Zhang's ["Levels of Autonomy for AI Agents"](https://arxiv.org/abs/2506.12469) (2025); their method of starting with no human help and adding it back until results meet the bar is the basis for the tree. The No AI level, the descriptions and the questions are mine. Shao et al. (2025), "Future of Work with AI Agents," Stanford. Shin, Kim, van Opheusden & Griffiths (2023), *PNAS*. Michael Hammer (1990), "Reengineering Work: Don't Automate, Obliterate," *Harvard Business Review*. *Moffatt v. Air Canada*, 2024 BCCRT 149.
