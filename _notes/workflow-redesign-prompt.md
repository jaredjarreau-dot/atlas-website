---
title: "The Workflow Redesign Prompt: A Novel Route From Inputs to Output"
seo_title: "Workflow Redesign Prompt for AI Job Redesign"
slug: workflow-redesign-prompt
date: 2026-12-11
order: 2
summary: "An open-source, copy-and-paste AI prompt: give it a workflow's inputs and output, and it proposes a simpler route, flags tasks to cut, finds where the work waits, and suggests how much AI each task should get."
seo_description: "An open-source AI prompt that proposes a simpler workflow from its inputs and output, flags tasks to cut, and suggests how much AI each task should get."
series: "Redesigning Roles: Open-Source Prompt"
---

This prompt gives an AI tool a workflow's inputs and its output, without today's workflow, and asks for a novel way to get there. It labels today's steps by the value they add, flags what to cut, and suggests how much AI each task in the new route should get, using the six levels from the [Find the Balance Point](/field-notes/find-the-balance-point.html) decision tree. It then checks each AI task against the tools you already have, such as Microsoft 365 Copilot, and marks it ready, needing setup, or a gap. It also finds where the work waits (approvals, handoffs, meetings), sets standards for what the AI should produce, draws a simple text flow map, compares today with the redesign in a table, and checks what the change does to the job itself. Paste it into any AI chat tool and replace the [brackets] with your own content.

<style>
.sg-prompt { position: relative; margin: 28px 0 36px; border: 1px solid var(--card-border); border-left: 4px solid var(--gold); border-radius: 6px; background: #F7F5F2; }
.sg-prompt pre { margin: 0; padding: 56px 24px 24px; white-space: pre-wrap; word-wrap: break-word; font-family: 'SFMono-Regular', Menlo, Consolas, monospace; font-size: 14px; line-height: 1.6; color: var(--text); }
.sg-copy { position: absolute; top: 12px; right: 12px; padding: 8px 18px; border: none; border-radius: 4px; background: var(--navy); color: var(--white); font: 600 14px 'Helvetica Neue', Helvetica, Arial, sans-serif; cursor: pointer; }
.sg-copy:hover, .sg-copy:focus-visible { background: var(--gold); outline: none; }
@media (max-width: 600px) { .sg-prompt pre { padding: 56px 16px 16px; font-size: 13px; } }
</style>

<p class="reuse"><em>Free to use, share and adapt under a <a href="https://creativecommons.org/licenses/by/4.0/">Creative Commons Attribution 4.0 license (CC BY 4.0)</a>. Please credit Atlas Strategies (atlas-strategies.co) and link back to this page.</em></p>

<div class="sg-prompt">
<button type="button" class="sg-copy" data-target="sg-prompt-text" aria-label="Copy the prompt to your clipboard">Copy prompt</button>
<pre id="sg-prompt-text">You are an experienced work-design consultant. I'm redesigning one workflow and want a novel way to get from the inputs to the output. Don't copy how we do it today.

WORKFLOW
- The output it must deliver: [the output, and what "good" looks like]
- The inputs it starts from: [the information, systems and people involved]
- How we do it today (optional, for comparison only): [the current steps]
- AI tools we already have: [for example, Microsoft 365 Copilot, the free Copilot Chat, Gemini in Google Workspace, or the AI features in our HR system; say which version or license if you know]
- Constraints: [rules, compliance, budget]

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
4. Tool fit: in a short table (Task | Tool and feature | Ready, Needs setup or Gap), cover each task with an AI level above Practitioner. Name which of our tools could do it and with what feature (for example, Copilot in Outlook, Teams, Excel or Forms; a Power Automate flow; a Copilot Studio agent). Ready means it works with the tools and licenses listed above (only mark Ready if it does); Needs setup means a license, admin setting, IT build or data connection; Gap means our tools can't do it yet. Write (verify) after any feature you aren't sure our version includes; don't assume. For a Gap, give the AI level the task can run at with today's tools.
5. Find where the work waits: approvals, handoffs, meetings and rework. For each, suggest how to remove or shorten the wait (for example, approve by exception within agreed limits, or replace a status meeting with a short written update).
6. Set AI output standards: for each task where AI produces something, say what it should produce (format and length) so no one has to summarize it.
7. Draw the new workflow as a text flow map: the steps in order, joined by arrows, each with its AI level in brackets. Put [WAIT: reason] at every approval, handoff or meeting that remains, even a short one. For example: 1. Intake form [Approver] → 2. Screen [Collaborator] → [WAIT: manager approval] → 3. Schedule [Observer] → Output
8. Name the risks in at most 4 bullets: where a mistake could go uncaught, what data the AI would need (and whether it's good enough), and what a person must still own.
9. Assumptions to check: 2 to 3 bullets on what this design takes for granted about our tools' features, our data and our approval rules, so we can confirm them before we start.
10. If I gave you today's steps, compare them in a table with two columns, Today and Redesigned, and these rows: number of steps, handoffs, approvals, where work waits, rough time, and the biggest risk.
11. Job quality check: in 3 to 5 bullets, say how the redesign changes the job of the person who does this work, using variety, ownership, agency, mastery, connection and workload. Flag any change that leaves a person only reviewing AI output, or that stacks too many judgment-heavy cases on one person.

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
5. **Confirm tool fit with IT.** What Copilot (or any AI tool) can do depends on your license and admin settings, and AI chat tools don't always know what your version includes. Ask IT which version you have and what's turned on. The free Copilot Chat and a paid Microsoft 365 Copilot license are very different tools.
6. **Check the data.** An AI-heavy workflow is only as good as its inputs. If the data isn't ready, that task steps back a level for now.
7. **Run the three checks.** Before you finalize, test the plan for the all-in investment (at your volume), for risk and governance, and for how much change the organization can absorb at once. See [the (Re)design Toolkit](/field-notes/before-you-finalize-the-plan.html).
8. **Test before it goes live.** Run the new workflow alongside the old one and check every output first.
9. **Keep it confidential.** NEVER paste employee names, pay, client data or other personal information into a public AI tool.

## What comes next

Once the workflow is redesigned, map the skills the new role needs with the open-source [Skills Gap Prompt](/field-notes/skills-gap-prompt.html).

*Shared at the AI Ready RVA workshop "What a Way to Make a Living: (Re)designing Roles and Identifying Skills in the Age of AI," December 11, 2026.*
