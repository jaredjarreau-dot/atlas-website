---
title: "The Skills Gap Prompt: Redesigning a Role Without Leaving People Behind"
seo_title: "The Skills Gap Prompt for Redesigned Roles"
slug: skills-gap-prompt
date: 2026-12-11
order: 1
summary: "An open-source, copy-and-paste AI prompt that compares a current job description with the redesigned role, shows the skills gap, and suggests how to develop the people in the role today."
seo_description: "An open-source, copy-and-paste AI prompt that compares a current job with the redesigned role, shows the skills gap, and suggests how to develop your people."
series: "Redesigning Roles: Open-Source Prompt"
---

This prompt compares a current job description with the redesigned version of the role. It identifies the skills and proficiency levels the new role needs, shows the gap, and suggests ways to develop the people in the role today. Paste it into any AI chat tool and replace the [brackets] with your own content.

**From the Dec 11 AI Ready RVA session:** [download the slides (PDF)](/downloads/AI_Ready_RVA_2026-12-11_slides.pdf), footnotes and sources included. The companion [Workflow Redesign Prompt](/field-notes/workflow-redesign-prompt.html) covers step 3.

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
<pre id="sg-prompt-text">You are an experienced compensation and job-architecture professional. I'm redesigning a job and need to understand how the skills change, and how to help the people in the role today develop the skills to be successful.

CURRENT JOB DESCRIPTION
[paste the current job description]

REDESIGNED ROLE
- Outputs this role delivers: [3-4 outputs]
- Tasks that stay with a person: [list]
- Tasks moving to AI, automation, contractors or another role: [list]

Use this proficiency scale throughout:
- Basic: does the task with guidance or a checklist
- Working: does it independently in routine situations
- Advanced: handles complex or unusual cases and coaches others
- Expert: sets the standard others follow; rare below senior or specialist roles

Please do the following.

1. Skills for the redesigned role. Name the closest O*NET occupation, with its SOC code. List the 6-8 most important skills for the tasks that stay with a person, using O*NET names where they fit. At least half must be specific to this job's work (knowledge areas, technical skills or tools), and no more than two can be general skills like communication or critical thinking. Calibrate levels to the role: for most non-manager roles, most skills should be Basic or Working. Table columns: Skill | Task it supports | Importance (1-5) | Level needed | What that level looks like here (one sentence) | Confidence (High, Medium or Low).
Include an AI skill only where a task uses an AI tool, and say what the person must be able to do with it.

2. The gap and how to close it (always include this table). Using the same skill names and scale, rate the level the current job description requires. Show one table: Skill | Current level | Needed level | Gap | How to close it | Time to close | Priority (High, Medium or Low).
- Gap: use only New, +2, +1, 0, -1 or Drops out.
- Order the rows by Gap, top to bottom: New, +2, +1, 0, -1, Drops out.
- How to close it: exactly one label per row, never two (if more than one fits, choose the main one): No gap, On-the-job practice, Mentoring, Short course, Project assignment, Certification, or Keep it warm (needed less, but keep it sharp as a backup). Use No gap for 0 and Keep it warm for -1 or Drops out.
- Time to close: in weeks or months, or "None" for No gap and Keep it warm.
Include skills from the current job that drop out or go down a level. Then add one line that starts "Carry-over skills:" naming skills that are needed less here but could be used in another role.

Rules:
- Don't add degrees, years of experience or certifications unless a task truly or legally requires one. If you do, explain why.
- Use neutral, inclusive language.
- Keep the whole answer under 700 words. Tables only, plus one short sentence before each table.
- If you're not sure of an O*NET name or SOC code, say so in the Confidence column.
- End with exactly this line: "This compares two jobs, not people. Confirm each person's actual skills with them and their manager before acting on it."</pre>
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

> **Results depend on the AI tool.** Each tool and model version follows the prompt a little differently, so your answer may look different from ours. In our testing (ten real Virginia job postings, November 2026), ChatGPT gave the most role-specific skills; Gemini and OpenAI's open model gpt-oss were well calibrated but more general, and gpt-oss often picked the wrong occupation code. Always check the occupation at onetonline.org.

## Review and edit before using

This prompt gives you a first draft, not an answer. Before you use the result:

1. **Check the occupation.** Look up the O*NET code it gives you at [onetonline.org](https://www.onetonline.org/). In testing, the AI tools sometimes picked the wrong occupation or code.
2. **Check the proficiency levels.** Are they realistic for this role, or inflated? AI tends to rate too many skills Advanced.
3. **Check what it says "drops out."** AI sometimes drops work that didn't actually move, like opening the office or researching a briefing.
4. **Check "How to close it."** The plan defaults to developing the people in the role. If a gap is too big or too slow to close that way, that's your cue to revisit the plan: bring in outside help while you build, or hire for it.
5. **Add what's missing.** The knowledge only someone who has done the job would know rarely shows up in a first draft.
6. **Cut what the work doesn't need.** Keep a degree, years of experience or a certification only if a task truly requires it.
7. **Confirm with people.** The prompt compares jobs, not people. Validate each person's actual skills with them and their manager before you build a development plan around them.
8. **Keep it confidential.** NEVER paste employee names, pay or other personal data online or into a public AI tool.

## What comes next

This prompt maps the **demand side**: the skills a redesigned role needs. The next step is the **supply side**: the skills your people have today. The gap between the two is what drives strategic workforce planning.

*Shared at the AI Ready RVA workshop "What a Way to Make a Living: (Re)designing Roles and Identifying Skills in the Age of AI," December 11, 2026.*
