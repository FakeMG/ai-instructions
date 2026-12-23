#!/usr/bin/env python3
"""Scaffold an orchestrator folder for the agent backlog loop.

Example:
  python scaffold.py --dest "C:\\work\\mygame-orchestrator" --project mygame \
    --profile unity --models codex=Luna,Sol \
    --slot "1|C:\\work\\mygame-1|clone|human" --slot "2|C:\\work\\mygame-2|clone|human"

Slot format: id|path|kind|owner   (kind: clone|worktree, owner: human|agent; both optional)
Standard library only.
"""
import argparse
import json
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
TEMPLATES = SKILL_DIR / "assets" / "templates"
PROFILES = SKILL_DIR / "assets" / "profiles"

BACKLOG_NOTES = {
    "file": "Backlog is `{path}`, kept outside the slots. Only you edit it, by changing each task's `status:` line. Workers never touch it.",
    "github": "Backlog is GitHub Issues. Statuses are labels (`ready`, `in-progress`, `needs-review`, `changes-requested`, `approved`, `done`). Use `gh issue` and `gh pr`. The task id is the issue number.",
    "linear": "Backlog is Linear. Use the Linear connector. Map statuses to workflow states. Human review is the issue/PR state the human sets.",
    "trello": "Backlog is Trello. Use the Trello connector. Statuses are board columns; a human moving the card is the review signal.",
    "notion": "Backlog is a Notion database. Use the Notion connector. Statuses are a status property; the human sets review outcomes.",
}

PR_STEPS = {
    "github": "Open or update the PR for `{branch}` with `gh pr create` / `gh pr edit`.",
    "gitlab": "Open or update the merge request for `{branch}` with `glab mr create` / `glab mr update`.",
    "other": "Push `{branch}` and put the full review description in your report (no PR tool is configured).",
}

APPROVAL_NOTES = {
    "label": (
        "Mode: `label`. Approval is a label on the PR. The human adds `approved` (go) or `changes-requested`. "
        "Read them with `gh pr view <pr> --json labels`. When a fix task finishes, remove both labels from the PR "
        "so the human decides again on the new commits."
    ),
    "comment": (
        "Mode: `comment`. Approval is a PR comment from {approver}: `/approve` or `/changes <what to fix>`. "
        "Read them with `gh pr view <pr> --json comments,commits`. Only the latest such comment made after the "
        "branch's latest commit counts, so a fix push automatically resets approval."
    ),
    "backlog-status": (
        "Mode: `backlog-status`. Approval is the status the human sets on the backlog item: `approved` or "
        "`changes_requested` ({where}). When a fix task finishes, set the item back to `needs_review`."
    ),
}

APPROVAL_WHERE = {
    "file": "the `status:` line in BACKLOG.md",
    "github": "the issue labels `approved` / `changes-requested`",
    "linear": "the Linear workflow state",
    "trello": "the Trello column",
    "notion": "the Notion status property",
}

MERGE_APPROVAL_CHECKS = {
    "label": "The PR must carry the `approved` label (`gh pr view {pr} --json labels`) and not `changes-requested`.",
    "comment": "The PR must have a `/approve` comment from {approver} made after the branch's latest commit (`gh pr view {pr} --json comments,commits`).",
    "backlog-status": "The orchestrator has already confirmed the human's approval on the backlog item; you cannot read the backlog, so do not look for it.",
}

MERGE_STEPS = {
    "github": "Merge it with `gh pr merge {pr} --{{MERGE_METHOD}} --delete-branch`.",
    "gitlab": "Merge it with `glab mr merge {pr} --remove-source-branch` (use the option matching the {{MERGE_METHOD}} method).",
    "other": "Merge it with the host's normal flow, using the {{MERGE_METHOD}} method.",
}

PROOF_METHODS = {
    "proof-branch": (
        "   Commit the proof files to the orphan branch `agent-proof` under `{id}/` (use a temporary\n"
        "   shallow clone in a temp folder OUTSIDE the slot so the slot's checkout and the open\n"
        "   editor are not disturbed), push it, and embed images/link files in the PR via blob URLs\n"
        "   (`.../blob/<sha>/{id}/<file>?raw=true`). Videos are links, not inline players."
    ),
    "commit": "   Commit small proof files (text, screenshots) to the task branch under `docs/proof/{id}/`. No video.",
    "tracker": "   Upload proof to the backlog item through the tracker's attachment API and link it in the PR.",
    "human": "   Do not upload. Keep the files in `{proof_dir}` and list their full paths in your report; the human will attach them.",
}


def parse_slot(raw):
    parts = raw.split("|")
    if len(parts) < 2:
        sys.exit(f"Bad --slot '{raw}'. Use id|path|kind|owner")
    sid, path = parts[0].strip(), parts[1].strip()
    kind = parts[2].strip() if len(parts) > 2 and parts[2].strip() else "clone"
    owner = parts[3].strip() if len(parts) > 3 and parts[3].strip() else "human"
    if kind not in ("clone", "worktree"):
        sys.exit(f"Slot {sid}: kind must be clone or worktree")
    if owner not in ("human", "agent"):
        sys.exit(f"Slot {sid}: owner must be human or agent")
    return {"id": sid, "path": path, "kind": kind, "owner": owner}


def q(value):
    """Single-quote a YAML scalar."""
    return "'" + str(value).replace("'", "''") + "'"


def render(text, mapping):
    for key, value in mapping.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def check_slots(slots, profile):
    warnings = []
    for s in slots:
        p = Path(s["path"])
        if not p.exists():
            warnings.append(f"slot {s['id']}: path does not exist here: {s['path']}")
            continue
        if not (p / ".git").exists():
            warnings.append(f"slot {s['id']}: not a git repo (no .git): {s['path']}")
        if profile == "unity" and not (p / "ProjectSettings" / "ProjectVersion.txt").exists():
            warnings.append(f"slot {s['id']}: no ProjectSettings/ProjectVersion.txt; is this a Unity project?")
        if profile == "unity" and s["kind"] == "worktree":
            warnings.append(f"slot {s['id']}: Unity slots should be full clones, not worktrees")
    return warnings


def build_yaml(a, slots, backlog_path, models, approval_mode):
    lines = [
        f"# Orchestrator config for {a.project}",
        f"profile: {a.profile}",
        "",
        "# The human creates the slots (and opens editors for human-owned ones).",
        "# To take a slot back, set \"hold\": true in state/slots/<id>.json.",
        "slots:",
    ]
    for s in slots:
        lines.append(f"  - {{ id: {s['id']}, path: {q(s['path'])}, kind: {s['kind']}, owner: {s['owner']} }}")
    lines += [
        "",
        "limits:",
        "  max_task_minutes: 90",
        "  stuck_after_minutes: 120",
        "",
        "review:",
        "  require_proof_check: true       # orchestrator checks report + PR for proof before needs_review",
        "",
        "# Idle gate (wait_for_work.py): costs no model tokens while waiting.",
        "idle:",
        "  max_wait_minutes: 5            # keep below your tool's command time limit",
        "  poll_seconds: 30               # local checks: state files, backlog file",
        "  remote_poll_seconds: 120       # gh calls (GitHub backlog, PR review state)",
        "  agent_poll_minutes: 30         # providers a script cannot read: wake the agent this often",
        "",
        "retention:",
        "  archive_days: 30               # finished tasks (state + reports) move to state/archive, deleted after this many days (0 = keep forever)",
        "  stash_remind_days: 14          # remind about leftover git stashes older than this (never deleted automatically)",
        "",
        "# No tool is configured: whichever tool starts the loop is the orchestrator, and it starts",
        "# workers with that same tool. It chooses model and reasoning level per task from the list",
        "# for its own tool. An empty list means whatever the tool offers.",
        "models:",
        f"  claude: [{', '.join(models['claude'])}]",
        f"  codex: [{', '.join(models['codex'])}]",
        "",
        "backlog:",
        f"  provider: {a.backlog}",
    ]
    if a.backlog == "file":
        lines.append(f"  path: {q(backlog_path)}")
    else:
        lines.append("  # TODO: add provider ids here (repo / team / board / database)")
    lines += [
        "",
        "pr:",
        f"  host: {a.pr_host}",
        f"  proof: {a.proof}",
        f"  merge_method: {a.merge_method}",
        "",
        "# PR review states are NOT used: one GitHub account means the author cannot approve their own PR.",
        "approval:",
        f"  mode: {approval_mode}                 # label | comment | backlog-status",
        f"  approver: {q(a.approver)}                 # comment mode: GitHub login whose /approve and /changes count (empty = the PR author, i.e. you)",
        "",
    ]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="Scaffold an agent backlog-loop orchestrator folder.")
    ap.add_argument("--dest", required=True, help="orchestrator folder to create (outside all slot repos)")
    ap.add_argument("--project", required=True)
    ap.add_argument("--profile", choices=["unity", "generic"], default="generic")
    ap.add_argument("--models", action="append", default=[], metavar="TOOL=A,B",
                    help="models the orchestrator may choose from when running in that tool, e.g. codex=Luna,Sol (repeatable; omit = whatever the tool offers)")
    ap.add_argument("--slot", action="append", required=True, help="id|path|kind|owner (repeatable)")
    ap.add_argument("--backlog", choices=list(BACKLOG_NOTES), default="file")
    ap.add_argument("--backlog-path", help="path for the file backlog (default: <dest>/BACKLOG.md)")
    ap.add_argument("--pr-host", choices=list(PR_STEPS), default="github")
    ap.add_argument("--proof", choices=list(PROOF_METHODS), default="proof-branch")
    ap.add_argument("--merge-method", choices=["squash", "merge", "rebase"], default="squash")
    ap.add_argument("--approval", choices=["auto", "label", "comment", "backlog-status"], default="auto",
                    help="how the human approves (auto: label for github backlogs, otherwise backlog-status)")
    ap.add_argument("--approver", default="", help="comment mode: GitHub login whose /approve and /changes count (default: the PR author)")
    ap.add_argument("--no-check", action="store_true", help="skip checking that slot paths exist")
    ap.add_argument("--force", action="store_true", help="overwrite existing files")
    a = ap.parse_args()

    approval_mode = a.approval if a.approval != "auto" else ("label" if a.backlog == "github" and a.pr_host == "github" else "backlog-status")
    if approval_mode in ("label", "comment") and a.pr_host != "github":
        sys.exit(f"--approval {approval_mode} needs --pr-host github. Use --approval backlog-status instead.")
    slots = [parse_slot(s) for s in a.slot]
    models = {"claude": [], "codex": []}
    for spec in a.models:
        tool, _, names = spec.partition("=")
        if tool.strip() not in models:
            sys.exit(f"--models: unknown tool '{tool}'. Use claude=... or codex=...")
        models[tool.strip()] = [m.strip() for m in names.split(",") if m.strip()]
    ids = [s["id"] for s in slots]
    if len(set(ids)) != len(ids):
        sys.exit("Slot ids must be unique")

    dest = Path(a.dest)
    for s in slots:
        try:
            if dest.resolve() == Path(s["path"]).resolve() or Path(s["path"]).resolve() in dest.resolve().parents:
                sys.exit(f"--dest must be outside slot {s['id']} ({s['path']})")
        except OSError:
            pass

    if not a.no_check:
        for w in check_slots(slots, a.profile):
            print("WARNING:", w)

    if dest.exists() and any(dest.iterdir()) and not a.force:
        sys.exit(f"{dest} is not empty. Use --force to overwrite files in it.")

    for sub in ("state/slots", "state/tasks", "reports"):
        (dest / sub).mkdir(parents=True, exist_ok=True)
    for keep in ("state/tasks/.gitkeep", "reports/.gitkeep"):
        (dest / keep).touch()

    backlog_path = a.backlog_path or str(dest / "BACKLOG.md")
    backlog_note = BACKLOG_NOTES[a.backlog].format(path=backlog_path)
    profile_text = (PROFILES / f"{a.profile}.md").read_text(encoding="utf-8")

    mapping = {
        "PROJECT": a.project,
        "MODELS_NOTE": (
            "the list for your own tool under `models` in `orchestrator.yaml` (`claude` or `codex`); "
            "if that list is empty, the models your tool offers"
        ),
        "BACKLOG_NOTE": backlog_note,
        "APPROVAL_NOTE": APPROVAL_NOTES[approval_mode].format(
            approver=("`" + a.approver + "`") if a.approver else "you (the PR author)",
            where=APPROVAL_WHERE[a.backlog],
        ),
    }
    worker_map = dict(mapping)
    worker_map.update(
        {
            "PROFILE": profile_text.rstrip(),
            "PROOF_METHOD": PROOF_METHODS[a.proof],
            "PR_STEP": PR_STEPS[a.pr_host],
        }
    )
    preflight = (TEMPLATES / "preflight-common.md.tmpl").read_text(encoding="utf-8").rstrip()
    worker_map["PREFLIGHT_COMMON"] = preflight
    merge_map = dict(worker_map)
    merge_map["MERGE_METHOD"] = a.merge_method
    merge_map["MERGE_APPROVAL_CHECK"] = MERGE_APPROVAL_CHECKS[approval_mode].format(
        pr="{pr}", approver=("`" + a.approver + "`") if a.approver else "the PR author")
    merge_map["MERGE_STEP"] = render(MERGE_STEPS[a.pr_host], {"MERGE_METHOD": a.merge_method})

    files = {
        "orchestrator.yaml": build_yaml(a, slots, backlog_path, models, approval_mode),
        "AGENTS.md": render((TEMPLATES / "AGENTS.md.tmpl").read_text(encoding="utf-8"), mapping),
        "CLAUDE.md": "@AGENTS.md\n",
        "worker-prompt.md": render((TEMPLATES / "worker-prompt.md.tmpl").read_text(encoding="utf-8"), worker_map),
        "followup-prompt.md": render((TEMPLATES / "followup-prompt.md.tmpl").read_text(encoding="utf-8"), worker_map),
        "merge-prompt.md": render((TEMPLATES / "merge-prompt.md.tmpl").read_text(encoding="utf-8"), merge_map),
        "wait_for_work.py": (TEMPLATES / "wait_for_work.py").read_text(encoding="utf-8"),
        "state/deferred.json": json.dumps({"tasks": {}}, indent=2) + "\n",
        "state/merged.json": json.dumps({"branches": []}, indent=2) + "\n",
        "state/stashes.json": json.dumps({"stashes": []}, indent=2) + "\n",
        "README.md": render((TEMPLATES / "README.md.tmpl").read_text(encoding="utf-8"), mapping),
    }
    if a.backlog == "file" and not a.backlog_path:
        files["BACKLOG.md"] = render((TEMPLATES / "BACKLOG.md.tmpl").read_text(encoding="utf-8"), mapping)

    for s in slots:
        files[f"state/slots/{s['id']}.json"] = json.dumps(
            {"id": s["id"], "status": "free", "hold": False, "task": None, "thread": None, "branch": None, "started": None},
            indent=2,
        ) + "\n"

    for rel, content in files.items():
        (dest / rel).write_text(content, encoding="utf-8", newline="\n")

    print(f"Created orchestrator in {dest}")
    for rel in sorted(files):
        print("  ", rel)
    todo = []
    if a.backlog != "file":
        todo.append(f"Add {a.backlog} ids to the backlog: block in orchestrator.yaml.")
    if a.profile == "generic":
        todo.append("Replace the TODO test/build commands in worker-prompt.md.")
    if todo:
        print("Next:")
        for t in todo:
            print("  -", t)


if __name__ == "__main__":
    main()
