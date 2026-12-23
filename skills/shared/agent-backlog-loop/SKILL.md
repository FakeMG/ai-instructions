---
name: agent-backlog-loop
description: Set up a reusable "backlog clear loop" for a project, where an orchestrator agent (Claude Code or Codex) picks tasks from a backlog, assigns each to a worker thread in a free "slot" (a full copy of the repo), waits for the worker's report, pushes a branch and PR with proof attached, waits for human review, then creates merge or fix tasks. Use this skill whenever the user wants to scaffold, set up, adapt or reuse this kind of multi-agent workflow for a new project, including phrases like "clear my backlog with agents", "assign tasks to threads", "several clones of the same repo", "Unity project with multiple editors open", "agents open PRs for me to review", "orchestrator for Claude and Codex", or "set up the backlog loop for my new project", even if they never say "orchestrator" or "skill".
---

# Agent backlog loop

Generates an orchestrator folder for a project: a config file, the loop instructions (as `AGENTS.md` for Codex and `CLAUDE.md` for Claude Code), a worker prompt, a backlog template, and state folders. The orchestrator agent reads those files and runs the loop; workers run in slots.

The loop, in one line: find a free slot → pick task(s) → branch → start a new worker thread → wait for its report → push + PR with proof → human reviews → merge task (merges, deletes the branch, archives the task's threads) or fix task → repeat. When idle it waits through a zero-token script instead of polling with the model.

## Step 1: Gather the configuration

Ask for only what the conversation doesn't already answer, in one message, with defaults offered:

| Item | Notes |
|---|---|
| Project name | used in file headers |
| Models | Per tool, which models the orchestrator may choose from (for example `codex=Luna,Sol`). It uses the list for whichever tool it is running in and picks model and reasoning level per task itself, so no routing table is needed. Leave a tool's list empty to use whatever it offers. |
| Slots | For each: id, path, kind (`clone` or `worktree`), owner (`human` or `agent`). The human decides how many. |
| Profile | `unity` or `generic` |
| Backlog | `file`, `github`, `linear`, `trello`, `notion`, plus where it lives |
| Approval | How the human approves: `label` (PR label `approved` / `changes-requested`), `comment` (`/approve`, `/changes ...` from a named login), or `backlog-status` (status on the backlog item). Default: `label` for GitHub backlogs, else `backlog-status`. PR review states are never used, because with one GitHub account the PR author can't approve their own PR. |
| PR host, proof method, merge method | `github` / `gitlab` / `other`; `proof-branch` / `commit` / `tracker` / `human`; `squash` (default) / `merge` / `rebase` |
| Orchestrator folder | Must be outside every slot repo, so state never ends up in a commit |

Unity projects: always `kind: clone`, `owner: human`. Unity can't share a folder between worktrees safely, the human creates each clone and opens its editor, and the loop never creates, moves, deletes, opens or closes anything about those slots.

## Step 2: Scaffold

```bash
python scripts/scaffold.py --dest "C:\work\mygame-orchestrator" \
  --project mygame --profile unity --models codex=Luna,Sol \
  --slot "1|C:\work\mygame-1|clone|human" \
  --slot "2|C:\work\mygame-2|clone|human" \
  --backlog file --pr-host github --proof proof-branch --merge-method squash --approval backlog-status
```

Slot format is `id|path|kind|owner` (kind and owner default to `clone` and `human`). Add `--no-check` when the paths don't exist on the machine running the script, which is the usual case in a chat sandbox. Without it, the script warns about slot paths that are missing, aren't git repos, or (for the unity profile) lack `ProjectSettings/ProjectVersion.txt`.

Where to write: if this session can write to the user's machine (Claude Code, Cowork), use the real folder. In a chat sandbox, scaffold into `/mnt/user-data/outputs/<project>-orchestrator`, zip it, send it, and tell the user to extract it where they want it and check the slot paths in `orchestrator.yaml`.

## Step 3: Complete what the script can't know

- **Backlog details.** For `github`, `linear`, `trello` or `notion`, add the repo, team or board ids to the `backlog:` block. `references/backlog-providers.md` has the status mapping per provider.
- **Python for the idle gate.** The generated `wait_for_work.py` needs Python 3 on PATH. If the user doesn't have it, say so now; without it the orchestrator falls back to a plain sleep between checks, which is less efficient.
- **Idle limits.** `idle.max_wait_minutes` must stay below the tool's command time limit. Ask if they know it; the default is 5 minutes.
- **Windows line endings.** Suggest a consistent `.gitattributes` / `core.autocrlf` across slots, because CRLF churn is a common cause of dirty trees.

## Step 4: Hand over

Tell the user to open the orchestrator folder in their tool and say "run the loop". Recommend a first test with a single slot and a trivial task, and say what to check: the thread appears in the app, the report file is written last, the slot returns to `free`.

The orchestrator starts worker threads with its own tool's built-in abilities, and the generated files deliberately don't explain how; the tools document that themselves. If the first test shows the tool can't start separate threads, tell the user and adjust together.

## Design rules to keep when customizing

These exist for reasons; changing one should be a conscious choice.

- **State lives in files, not conversation.** The orchestrator re-reads `orchestrator.yaml` and `state/` every iteration, because long agent sessions lose or drift context.
- **The report is the completion signal and is written last.** Its existence means the worker is done. This works the same for CLI processes and app threads, and doesn't depend on any app notifying the orchestrator.
- **Human-owned slots are never reshaped.** No worktree creation, no `git clean -x`, no deleting ignored folders, no closing editors. An open editor holds the project; reopening is slow.
- **Dirty trees must not lock a slot forever.** Workers triage at preflight: revert known engine noise, otherwise stash with a labeled message and tell the human, and only mark `BLOCKED` when the tree can't be made clean. A `hold` flag lets the human take a slot back.
- **Stuck is non-fatal.** A slot with no report past `stuck_after_minutes` is marked `stuck`, the human is told, and the loop continues with other slots.
- **Proof is real or labeled "Not verified".** Fabricated or implied verification is worse than none. Workers attach screenshots, logs, test results or video to the PR, and list what they could not check.
- **Approval comes from a signal only the human sets, never a PR review.** With a single GitHub account the agents' PRs are authored by the human, who can't approve them. Be honest with the user that, on one account, "only the human approves" is enforced by instruction, not by GitHub: a worker could in principle add the label or comment. A second account or GitHub App for the agents would enforce it; offer that if they want hard separation. Comment mode ignores approvals older than the branch's latest commit, so a fix push resets approval.
- **Nothing merges without human approval.** Approval creates a merge task; rejection creates a fix task on the same branch, in the same slot when it's free, so no extra reimport is needed.
- **Related work reuses live threads.** A change request, or any later task related to an earlier one (same feature, dependency, overlapping files, same branch), goes into that task's existing thread through a short follow-up (`followup-prompt.md`) instead of a new thread, so the context isn't lost. The thread lives in one slot, so the task waits for that slot rather than starting elsewhere; only if that slot is stuck, blocked or on hold (or the thread can't be messaged) does the orchestrator start a new thread with the task and the previous report, and it says so. The orchestrator uses judgment and prefers a new thread for unrelated work or a thread that has already been through many rounds. The follow-up redoes preflight, because another task may have used the slot in between.
- **Merged branches are removed, threads archived.** The merge worker merges, then deletes the branch remotely and in its own slot (never the base branch, protected branches or `agent-proof`). Other slots drop their local copy at their next preflight, from a list of merged branches the orchestrator passes in; the orchestrator never touches human-owned slots. After a successful merge the orchestrator archives the task's threads, except any thread another unfinished task still uses (that one goes when the last task using it is merged).
- **Idle costs no tokens.** When there is nothing to do, the orchestrator runs `wait_for_work.py` (file reads and `gh` only), stays silent, and starts a full iteration only on `WORK:`. Deferred tasks are recorded in `state/deferred.json` so a task it chose not to start can't wake it repeatedly. It can read `file` and `github` backlogs itself; for other providers it wakes the agent on a slow timer.
- **The orchestrator chooses model and reasoning level.** No hardcoded routing table; it weighs difficulty and risk per task and records its choice and reason in task state.
- **Don't document the tools' own features.** Claude and Codex explain how to use their apps; the generated instructions say what to achieve, not how to operate the app.
- **The tool is not configured.** Whichever tool starts the loop (Claude or Codex) is the orchestrator and starts workers with the same tool. Both `AGENTS.md` and `CLAUDE.md` are generated so either tool finds the instructions. Don't build cross-tool orchestration unless the user asks.

## Reference files

- `references/backlog-providers.md`: the five backlog operations and how each provider maps them
- `references/proof.md`: proof publishing options and when to use each
