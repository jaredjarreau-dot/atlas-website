---
title: "The Workflow Redesign Prompt: A Fresh Route From Inputs to Output"
seo_title: "Workflow Redesign Prompt for AI Job Redesign"
slug: workflow-redesign-prompt
date: 2026-12-11
summary: "A free, copy-and-paste AI prompt: give it a workflow's inputs and output, and it proposes a simpler route, flags tasks to cut, finds where the work waits, and suggests how much AI each task should get."
seo_description: "A free AI prompt that proposes a simpler workflow from its inputs and output, flags tasks to cut, and suggests how much AI each task should get."
---

This prompt gives an AI tool a workflow's inputs and its output, without today's route, and asks for a fresh way to get there. It labels today's steps by the value they add, flags what to cut, and suggests how much AI each task in the new route should get, using the six levels from the [Find the Balance Point](/field-notes/find-the-balance-point.html) decision tree. It also finds where the work waits (approvals, handoffs, meetings), sets standards for what the AI should produce, draws a simple text flow map, compares today with the redesign in a table, and checks what the change does to the job itself. Paste it into any AI chat tool and replace the [brackets] with your own content.

<style>
.sg-prompt { position: relative; margin: 28px 0 36px; border: 1px solid var(--card-border); border-left: 4px solid var(--gold); border-radius: 6px; background: #F7F5F2; }
.sg-prompt pre { margin: 0; padding: 56px 24px 24px; white-space: pre-wrap; word-wrap: break-word; font-family: 'SFMono-Regular', Menlo, Consolas, monospace; font-size: 14px; line-height: 1.6; color: var(--text); }
.sg-copy { position: absolute; top: 12px; right: 12px; padding: 8px 18px; border: none; border-radius: 4px; background: var(--navy); color: var(--white); font: 600 14px 'Helvetica Neue', Helvetica, Arial, sans-serif; cursor: pointer; }
.sg-copy:hover, .sg-copy:focus-visible { background: var(--gold); outline: none; }
@media (max-width: 600px) { .sg-prompt pre { padding: 56px 16px 16px; font-size: 13px; } }
</style>

<div class="sg-prompt">
<button type="button" class="sg-copy" data-target="sg-prompt-text" aria-label="Copy the prompt to your clipboard">Copy prompt</button>
<pre id="sg-prompt-text">You are an experienced work-design consultant. I'm redesigning one workflow and want a fresh way to get from the inputs to the output. Don't copy how we do it today.

WORKFLOW
- The output it must deliver: [the output, and what "good" looks like]
- The inputs it starts from: [the information, systems and people involved]
- How we do it today (optional, for comparison only): [the current steps]
- Constraints: [rules, compliance, budget, the tools we have]

YOUR TASK
1. If I gave you today's steps, list them first and label each one Essential, Supports or No value for the output, with what happens to it in the redesign: kept, combined, automated or cut (and why).
2. Then, ignoring today's route, design the simplest workflow that turns these inputs into this output. Don't change the output.
3. Show the new workflow in one table (at most 8 rows, one line per cell) with these columns: Task | What it adds to the output | Value (Essential, Supports or No value) | AI level | Why that level (one line). For the AI level, use these six levels, from the most AI to none, starting from Observer and stopping at the first level that keeps the work good and safe:
   - Observer: AI runs it on its own; a person monitors
   - Approver: AI does it; a person handles the exceptions
   - Consultant: AI leads and checks in at key moments
   - Collaborator: a person and AI plan and do it together
   - Operator: a person directs; AI acts only when asked
   - Practitioner: no AI; a person does it
   Approver means AI does the task and a person handles only the exceptions. A person signing off on their own decision is Practitioner or Operator.
4. Find where the work waits: approvals, handoffs, meetings and rework. For each, suggest how to remove or shorten the wait (for example, approve by exception within agreed limits, or replace a status meeting with a short written update).
5. Set AI output standards: for each task where AI produces something, say what it should produce (format and length) so no one has to summarize it.
6. Draw the new workflow as a text flow map: the steps in order, joined by arrows, each with its AI level in brackets. Put [WAIT: reason] at every approval, handoff or meeting that remains, even a short one. For example: 1. Intake form [Approver] → 2. Screen [Collaborator] → [WAIT: manager approval] → 3. Schedule [Observer] → Output
7. Name the risks in at most 4 bullets: where a mistake could go uncaught, what data the AI would need (and whether it's good enough), and what a person must still own.
8. Assumptions to check: 2 to 3 bullets on what this design takes for granted about our tools' features, our data and our approval rules, so we can confirm them before we start.
9. If I gave you today's steps, compare them in a table with two columns, Today and Redesigned, and these rows: number of steps, handoffs, approvals, where work waits, rough time, and the biggest risk.
10. Job quality check: in 3 to 5 bullets, say how the redesign changes the job of the person who does this work, using variety, whole job, impact, agency, mastery and connection. Flag any change that leaves a person only reviewing AI output.

Keep the whole answer under 1,000 words (two to three pages): short bullets, short table cells, no introduction. If something important is missing, ask me before you answer.
End with exactly this line: "This is a starting point. The people who do the work today should review it before anything changes."</pre>
</div>

<script>
document.querySelectorAll('.sg-copy').forEach(function (btn) {
  btn.addEventListener('click', function () {
    var text = document.getElementById(btn.dataset.target).innerText;
    var done = function () {
      btn.textContent = 'Copied!';
      setTimeout(function () { btn.textContent = 'Copy prompt'; }, 2000);
    };
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(done);
    } else {
      var ta = document.createElement('textarea');
      ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); done(); } finally { document.body.removeChild(ta); }
    }
  });
});
</script>

> **Results depend on the AI tool.** Each tool and model version follows the prompt a little differently, so your answer may look different from ours. In our testing (six workflows, four AI tools, November–December 2026), **Claude Opus 5.5 performed best**: it completed every section and stayed within two to three pages. ChatGPT in thinking mode was just as complete but ran longer; Gemini 2.5 Flash and OpenAI's open model gpt-oss skipped parts. Every tool sometimes mislabels the AI level, so check those first.

## Review and edit before using

This prompt gives you a brainstorm, not a decision. You're still accountable for the process, and you judge whether the solution works.

1. **Check the output first.** If the AI changed what the workflow delivers, start over. The output is the point.
2. **Question every cut.** Some tasks exist for a reason the AI can't see: a regulation, a customer promise, an audit trail.
3. **Look at every [WAIT].** Each one is an approval, handoff or meeting. Ask whether it's still needed, or whether it can work by exception.
4. **Walk the levels yourself.** Use the AI's suggested level as a starting point, then run each task through the decision tree with the people who do the work.
5. **Check the data.** An AI-heavy workflow is only as good as its inputs. If the data isn't ready, that task steps back a level for now.
6. **Run the two checks.** Before you finalize, test the plan for the all-in cost (at your volume) and for risk and governance. See [Before You Finalize the Plan](/field-notes/before-you-finalize-the-plan.html).
7. **Test before it goes live.** Run the new workflow alongside the old one and check every output first.
8. **Keep it confidential.** NEVER paste employee names, pay, client data or other personal information into a public AI tool.

## What comes next

Once the workflow is redesigned, map the skills the new role needs with the free [Skills Gap Prompt](/field-notes/skills-gap-prompt.html).

*Built for the AI Ready RVA HR Cohort workshop, December 11, 2026.*
