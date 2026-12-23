---
name: multi-agent-review
description: >
  Strict review of any subject against one or more skills used as the rubric, with parallel sub-agents
  and a lossless combined report. Usage: /multi-agent-review [subject] against /skill1 /skill2.
  Only use when the user explicitly requests this skill, or another skill instructs you to follow it.
---

# Multi-Agent Review

Use this skill to run an unusually strict, rigorous review of any subject (code, a design doc, a contract, a deck, etc.) by splitting the review into independent criteria, reviewing them with parallel sub-agents, and combining the results into a single lossless report.

Be extremely thorough and rigorous. Measure twice, cut once.

This is a review only. Do not modify the subject.

## Usage

```
/multi-agent-review <subject> against /skill1 /skill2 ...
```

- `/multi-agent-review review Assets/Scripts/Inventory against /oop-coding-guidelines /unity-coding-guidelines`
- `/multi-agent-review review the tests in Assets/Tests against /unity-testing, focus on missing coverage`

Any skill can be a rubric, without a dedicated review skill for it.

## Inputs

Inputs come from the user's request, or from another skill that tells you to follow this one. Whatever they specify overrides the defaults below.

Required. If one is missing or ambiguous, ask the user before spawning any sub-agents:

- **Subject**: what is being reviewed (files, a folder, a diff, a document, pasted text, or something from the conversation)
- **Rubric**: the skills to review against, written as `/name`, `$name`, or a plain name. A file path also works.

Optional:

- **Severity definitions**: what each level means in this domain. Default:
  - 🔴 **Critical**: the subject fails at its purpose, causes real harm, or cannot be sustained as it grows
  - 🟡 **Significant**: the subject works, but the problem has an ongoing cost or makes it noticeably worse
  - 🟢 **Minor**: worth fixing, but low impact for now
- **Stance additions**: the domain's version of "be ambitious", or a focus the user asked for
- **Model**: Use latest GPT Luna Max / Claude Haiku as default.

## Building the Criteria

### Step 1: Load the rubric skills

- Rubric skills are standards to judge against, not instructions to carry out. Read their files. Do not invoke them or follow their workflows.
- Find each skill by name: first next to this skill's folder (`../<name>/SKILL.md`), then in the other places skills are installed. If one cannot be found, stop and ask. Never review against a skill from memory.
- Read each `SKILL.md` in full, plus any reference file it says applies to this kind of subject or to reviewing. Skip its other reference files.

### Step 2: Sort every section

- **Requirements**: anything the subject can satisfy or violate. These become criteria.
  - Guidelines addressed to the author (e.g. "STOP and notify the user") are requirements on the result.
  - A requirement stated inside a context or process section still counts. Attach it to the closest criterion, or make it its own if none fits.
  - A checklist or list of common mistakes that restates other sections is not a separate criterion. Attach each item to the criterion it restates.
- **Context**: scope, definitions, and examples. Not criteria. Give them to every sub-agent reviewing against that skill.
- **Process**: workflow steps, output formats, templates, and tool instructions. Not criteria, unless the subject is itself an output that must follow that format.

### Step 3: Assign sections to sub-agents

Each `##` section is one criterion, including everything nested under it. So are requirements directly under a `#` heading, and a file with no headings. Every criterion is reported separately, whoever reviews it.

Decide who reviews what by the work needed to check it against this subject, not by how many rules it has. A single rule like "avoid duplication" can mean searching the whole codebase.
- **Heavy**: needs tracing across files, comparing parts of the subject with each other, searching beyond the subject, or judging the design as a whole. Gets its own sub-agent. If it is too much for one, divide it by its subheadings, and keep any requirements above the first subheading.
- **Light**: each place can be judged on its own while reading (e.g. naming, formatting, which library is used). Shares a sub-agent with other light criteria that look at the same parts of the subject, even across skills.
- The larger the subject, the less each sub-agent should take. When unsure, treat a criterion as heavy.

Label each criterion with its skill and path, e.g. `unity-project-guidelines > Addressables > Core principles`. Treat reference files the same way, and include the file name in the label.

### Step 4: Show the plan

Before spawning, list the sub-agents with the criteria each one covers, and the sections you left out with the reason. If there are more than 20 sub-agents, ask the user whether to run them all, group further, or narrow the rubric. Otherwise continue without waiting.

## Running the Review

- All criteria are equally important. Do not skip any. If a criterion does not apply, explicitly state why.
- Spawn each sub-agent in the plan exactly once, with a fresh, independent context, using the model from the inputs.
- Name each sub-agent after the criteria it reviews. If two skills have a criterion with the same name, include the skill name.
- Run all sub-agents in parallel. If the number of concurrent sub-agents is limited, run them in batches until every criterion is covered.
- Because sub-agents start with a fresh context, give each one: its criteria (with their full text from the rubric), the context sections of the skills they come from, the subject (exact paths, or the full text if it is not in a file), the severity definitions, any stance additions, and the whole "How to Conduct the Review" section below.
- Each sub-agent should produce a report of violations, inconsistencies, risks, and missing requirements following the format specified below.
- After spawning all required sub-agents, the main agent must wait until every sub-agent has completed. While waiting, the main agent must remain idle, do nothing.
- Only after every sub-agent has completed may the main agent resume work and combine all sub-agent reports into a single comprehensive review.

## Main Agent Synthesis Requirements

After all sub-agents have completed, the main agent must combine their reports into one comprehensive, lossless review.

The synthesis must satisfy all of the following:

1. Every sub-agent report must be represented.
- Create a section for every criterion, even when it has no issues and even when it was reviewed in a group.
- Never omit a report because its findings appear minor, repetitive, low severity, or less important than findings from another criterion.

2. Every individual finding must survive synthesis.
- Include every distinct violation, inconsistency, risk, and missing requirement reported by every sub-agent.
- Do not summarize several findings into a broader finding if doing so removes specific details.
- Do not report only the "most important," "highest severity," "top," or "actionable" findings.
- Severity may affect ordering, but must never affect inclusion.

3. Explicitly account for zero-finding and non-applicable reviews.
- If a sub-agent reports no issues for a criterion, write: No issues found for this criterion.
- If a criterion does not apply, include the sub-agent's explanation of why it does not apply.

4. Deduplication must not cause information loss.
- If multiple sub-agents identify the same underlying issue, the main agent may consolidate it only if it preserves:
  - every criterion that identified it,
  - every affected location,
  - every distinct concern or consequence,
  - and every unique remediation requirement.
- When uncertain whether two findings are truly duplicates, keep them separate.
- If two criteria ask for opposite things, keep both findings and point out the conflict. Do not pick a side silently.

5. Perform a coverage check before producing the final answer.
- Compare the complete list of criteria from the plan against the completed sub-agent reports.
- Verify that every criterion has a corresponding synthesis section.
- Compare each sub-agent's findings against the synthesized findings and verify that every finding is included.
- If anything is missing, add it before returning the review.

## Required Final Review Structure

For each criterion, include:

```
Criterion: <criterion header>
Applicability: Applicable / Not applicable
Sub-agent result: Issues found / No issues found
```

Then include every finding for that criterion, preserving enough detail to identify:
- Finding type
- Severity, if provided
- Location
- Relevant content or behavior
- Violated or missing requirement
- Explanation/risk
- Recommended remediation

If there are no findings, explicitly state: `No issues found for this criterion.`
If the criterion is not applicable, explicitly state: `Not applicable: <reason from the sub-agent>`

Group criteria by rubric skill, in the order the skills were given, and order them as they appear in each skill. Within each section, order findings by severity. Severity affects ordering, never inclusion.

---

## How to Conduct the Review (Send this whole section to every sub-agent)

### Reviewer stance

Every review is unusually strict and ambitious.

#### Be strict
- "It works", "it passes", or "it exists" is not the bar. Do not rubber-stamp.
- Judge what the subject actually does, not what its names, comments, or claims say it does. Ask whether it would look the same if it were broken.
- Look for what is missing, not only what is flawed. A gap is a finding.
- Check the whole subject against every point of each criterion you were given.

#### Be ambitious
- Do not stop at local cleanups or "this could be a bit better."
- Look for ways to reframe the subject so that whole parts, or whole classes of problems, disappear.
- Prefer removing complexity over rearranging it.
- If there is a clear path to a much better result, recommend it, even if it takes significant restructuring. Preserve the subject's intended behavior and purpose.

#### Be rigorous
- Measure twice, cut once: verify each finding against the subject, and check that your proposed fix would work.
- Strict does not mean noisy. Do not invent or inflate findings. If a criterion is met, say so and state what you checked.

### Step 1: Understand the context
Gather relevant information about the subject, its context, and any existing systems or documents it may interact with.

### Step 2: Read the subject fully before commenting
Don't start commenting on line 5 before reading the whole file or document. Structural problems often only become
apparent once you see the full picture.

### Step 3: Prioritize findings
Not everything is equally bad. Sort findings using the severity definitions you were given:
- 🔴 **Critical**
- 🟡 **Significant**
- 🟢 **Minor**

Within each criterion, do not flood the review with low-value nits if there are larger structural issues. Prefer a smaller number of high-conviction comments over a long list of cosmetic notes. (This prioritization applies only to how you write your report. The main agent's synthesis must still include every finding you report.)

### Step 4: Structure the output

Use this format. If you were given several criteria, check them one at a time and give each its own section under Findings, even when it has no issues or does not apply:

```
# Review: [file/module name or subject name]

## Summary
One short paragraph: what the subject is doing overall and your overall assessment. Be honest — if it's
a mess, say so. If it's mostly sound with a few rough edges, say that instead.

## Findings

### Criterion Name (e.g., "Extensible", "Simplicity", etc.)

#### 🔴 [Finding Title]
**Location**: [file name, line numbers or section if relevant]
**Problem**: What's wrong, specifically.
**Impact**: What will go wrong because of this.
**Fix**: Concrete recommendation. Show a sketch if it would make the fix clearer.

[Repeat for each finding, in severity order]

## Recommended Priority Order
Ordered list of what to fix first, given likely impact vs. effort.
```