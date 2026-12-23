#!/usr/bin/env python3
"""Block until the orchestrator has something to do. Uses no model tokens.

Run from anywhere:  python wait_for_work.py
Prints exactly one line, then exits 0:
  WORK: <reason>   -> run a full loop iteration
  IDLE: ...        -> nothing to do; run this script again, with no commentary

It only reads files (and `gh`, for GitHub backlogs), so waiting here costs nothing.
Settings come from the `idle:` block of orchestrator.yaml (simple `key: value` lines).
Options for testing: --once (single check, no waiting), --max-wait-seconds N.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent


# ---------- config / state helpers ----------

def parse_cfg():
    """Tiny parser for the generated orchestrator.yaml: top-level keys and one nested level."""
    cfg, block = {}, None
    path = ROOT / "orchestrator.yaml"
    if not path.exists():
        return cfg
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = re.sub(r"\s+#.*$", "", raw.rstrip())
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^(\w+):\s*(.*)$", line)
        if m:
            key, val = m.groups()
            if val == "":
                block = key
                cfg.setdefault(block, {})
            else:
                block = None
                cfg[key] = clean(val)
            continue
        m = re.match(r"^\s+(\w+):\s*(.*)$", line)
        if m and block:
            cfg[block][m.group(1)] = clean(m.group(2))
    return cfg


def clean(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == "'" and v[-1] == "'":
        return v[1:-1].replace("''", "'")
    return v


def num(v, default):
    try:
        return float(v)
    except (TypeError, ValueError):
        return default


def read_json(path, default):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def load_dir(sub):
    out = []
    for f in sorted((ROOT / "state" / sub).glob("*.json")):
        d = read_json(f, None)
        if isinstance(d, dict):
            d.setdefault("id", f.stem)
            out.append(d)
    return out


def parse_time(s):
    try:
        dt = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        return None


# ---------- backlog readers ----------

def file_backlog(path):
    tasks, cur = {}, None
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError:
        return tasks
    for line in text.splitlines():
        m = re.match(r"^###\s+(\S+)\s*(.*)$", line)
        if m:
            cur = m.group(1)
            tasks[cur] = {}
            continue
        m = re.match(r"^-\s+(\w+):\s*(.*)$", line)
        if m and cur:
            tasks[cur][m.group(1)] = m.group(2).strip()
    return tasks


def gh_json(args):
    try:
        r = subprocess.run(["gh"] + args, capture_output=True, text=True, timeout=45)
        return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None
    except (OSError, ValueError, subprocess.SubprocessError):
        return None


# ---------- housekeeping (zero tokens) ----------

def housekeeping(cfg):
    """Archive finished task families and prune old archives. Never raises."""
    try:
        tasks = {}
        for f in (ROOT / "state" / "tasks").glob("*.json"):
            d = read_json(f, None)
            if isinstance(d, dict):
                tasks[str(d.get("id", f.stem))] = (f, d)
        for tid, (_, d) in list(tasks.items()):
            if d.get("status") != "done" or d.get("parent"):
                continue
            family = [tid] + [cid for cid, (_, cd) in tasks.items() if str(cd.get("parent")) == tid]
            if any(tasks[fid][1].get("status") == "in_progress" for fid in family):
                continue  # something in this family is still running
            dest = ROOT / "state" / "archive" / tid
            (dest / "tasks").mkdir(parents=True, exist_ok=True)
            (dest / "reports").mkdir(parents=True, exist_ok=True)
            for fid in family:
                src = tasks[fid][0]
                if src.exists():
                    os.replace(src, dest / "tasks" / src.name)
                rep = ROOT / "reports" / f"{fid}.md"
                if rep.exists():
                    os.replace(rep, dest / "reports" / rep.name)
            os.utime(dest, None)  # archive age counts from now
        days = num(cfg.get("retention", {}).get("archive_days"), 30)
        if days > 0:
            cutoff = time.time() - days * 86400
            for d in (ROOT / "state" / "archive").glob("*"):
                if d.is_dir() and d.stat().st_mtime < cutoff:
                    shutil.rmtree(d, ignore_errors=True)
    except OSError:
        pass


# ---------- the check ----------

def review_decision(cfg, waiting, remote_allowed):
    """Return 'review-decision <id> <approved|changes_requested>' or None.

    PR reviews are never used: with one GitHub account the author cannot approve their own PR.
    """
    provider = cfg.get("backlog", {}).get("provider", "file")
    approval = cfg.get("approval", {})
    mode = approval.get("mode", "backlog-status")
    approver = approval.get("approver", "")
    have_gh = bool(shutil.which("gh"))

    if mode == "backlog-status":
        if provider == "file":
            backlog = file_backlog(cfg.get("backlog", {}).get("path", str(ROOT / "BACKLOG.md")))
            for t in waiting:
                st = backlog.get(t["id"], {}).get("status", "")
                if st in ("approved", "changes_requested"):
                    return f"review-decision {t['id']} {st}"
        elif provider == "github" and remote_allowed and have_gh:
            for t in waiting:
                d = gh_json(["issue", "view", str(t["id"]), "--json", "labels"])
                names = {l.get("name") for l in (d or {}).get("labels", [])}
                if "approved" in names:
                    return f"review-decision {t['id']} approved"
                if "changes-requested" in names:
                    return f"review-decision {t['id']} changes_requested"
        return None

    if not (remote_allowed and have_gh):
        return None
    for t in waiting:
        if not t.get("pr"):
            continue
        d = gh_json(["pr", "view", str(t["pr"]), "--json", "labels,comments,commits,author"])
        if not d:
            continue
        if mode == "label":
            names = {l.get("name") for l in d.get("labels", [])}
            if "approved" in names:
                return f"review-decision {t['id']} approved"
            if "changes-requested" in names:
                return f"review-decision {t['id']} changes_requested"
        elif mode == "comment":
            who = approver or (d.get("author") or {}).get("login", "")
            commits = d.get("commits") or []
            last = None
            if commits:
                last = parse_time(commits[-1].get("committedDate") or commits[-1].get("authoredDate"))
            decision = None
            for c in d.get("comments") or []:
                if (c.get("author") or {}).get("login") != who:
                    continue
                when = parse_time(c.get("createdAt"))
                if last and when and when <= last:
                    continue  # a newer push resets earlier decisions
                body = (c.get("body") or "").lstrip()
                if body.startswith("/approve"):
                    decision = "approved"
                elif body.startswith("/changes"):
                    decision = "changes_requested"
            if decision:
                return f"review-decision {t['id']} {decision}"
    return None


def check(cfg, state, remote_allowed):
    slots, tasks = state["slots"], state["tasks"]
    provider = cfg.get("backlog", {}).get("provider", "file")
    stuck_min = num(cfg.get("limits", {}).get("stuck_after_minutes"), 120)

    # 1. finished workers: task in progress and its report exists
    for t in tasks:
        if t.get("status") == "in_progress" and (ROOT / "reports" / f"{t['id']}.md").exists():
            return f"report-ready {t['id']}"

    # 2. stuck workers
    now = datetime.now(timezone.utc)
    for s in slots:
        if s.get("status") == "busy":
            started = parse_time(s.get("started"))
            if started and (now - started).total_seconds() > stuck_min * 60:
                return f"stuck slot {s['id']}"

    # 3. human review decisions (signal depends on approval.mode)
    waiting = [t for t in tasks if t.get("status") == "needs_review"]
    if waiting:
        found = review_decision(cfg, waiting, remote_allowed)
        if found:
            return found

    # 4. ready task + free slot
    free = [s for s in slots if s.get("status") == "free" and not s.get("hold")]
    if free:
        busy_snapshot = ",".join(sorted(str(s["id"]) for s in slots if s.get("status") == "busy"))
        deferred = read_json(ROOT / "state" / "deferred.json", {}).get("tasks", {})
        # tasks the orchestrator created (fix/merge) and has not started yet
        for t in tasks:
            if t.get("status") != "ready" or deferred.get(str(t["id"])) == busy_snapshot:
                continue
            need = t.get("wait_for_slot")
            home = next((s for s in slots if str(s["id"]) == str(need)), None) if need else None
            # a fix must wait for the slot holding its thread, unless that slot cannot be used any more
            usable_home = home is not None and home.get("status") in ("free", "busy") and not home.get("hold")
            cands = [s for s in free if s is home] if usable_home else free
            if cands:
                return f"pending-task {t['id']} slot {cands[0]['id']}"
        ready = []
        if provider == "file":
            backlog = file_backlog(cfg.get("backlog", {}).get("path", str(ROOT / "BACKLOG.md")))
            ready = [tid for tid, f in backlog.items() if f.get("status") == "ready"]
        elif provider == "github" and remote_allowed and shutil.which("gh"):
            d = gh_json(["issue", "list", "--label", "ready", "--state", "open", "--json", "number", "--limit", "50"])
            ready = [str(i["number"]) for i in (d or [])]
        claimed = {str(t["id"]) for t in tasks}  # already has a state file (e.g. waiting for its thread's slot)
        for tid in ready:
            if tid not in claimed and deferred.get(tid) != busy_snapshot:
                return f"ready-task {tid} free-slot {free[0]['id']}"

    # 5. things a script cannot read: wake the agent on a slow timer
    mode = cfg.get("approval", {}).get("mode", "backlog-status")
    gh_ok = bool(shutil.which("gh"))
    gh_needed = provider == "github" or mode in ("label", "comment")
    needs_agent_poll = provider not in ("file", "github") or (gh_needed and not gh_ok)
    if needs_agent_poll:
        stamp = ROOT / "state" / ".last_agent_poll"
        interval = num(cfg.get("idle", {}).get("agent_poll_minutes"), 30) * 60
        if not stamp.exists() or time.time() - stamp.stat().st_mtime >= interval:
            stamp.parent.mkdir(parents=True, exist_ok=True)
            stamp.touch()
            return "poll-backlog (script cannot read this provider or approval signal)"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--max-wait-seconds", type=float)
    a = ap.parse_args()

    cfg = parse_cfg()
    housekeeping(cfg)
    idle = cfg.get("idle", {})
    max_wait = a.max_wait_seconds if a.max_wait_seconds is not None else num(idle.get("max_wait_minutes"), 5) * 60
    poll = max(1.0, num(idle.get("poll_seconds"), 30))
    remote_every = max(poll, num(idle.get("remote_poll_seconds"), 120))

    start = time.time()
    last_remote = 0.0
    while True:
        remote_allowed = (time.time() - last_remote) >= remote_every
        if remote_allowed:
            last_remote = time.time()
        state = {"slots": load_dir("slots"), "tasks": load_dir("tasks")}
        reason = check(cfg, state, remote_allowed)
        if reason:
            print(f"WORK: {reason}")
            return 0
        remaining = max_wait - (time.time() - start)
        if a.once or remaining <= 0:
            print("IDLE: nothing to do. Run this script again.")
            return 0
        time.sleep(min(poll, remaining))


if __name__ == "__main__":
    sys.exit(main())
