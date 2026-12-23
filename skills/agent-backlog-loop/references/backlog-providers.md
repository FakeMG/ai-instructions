# Backlog providers

The loop needs five operations from any backlog:

```
list_ready()                      -> tasks with touches, depends_on
set_status(id, status, note)      ready | in_progress | needs_review | changes_requested | approved | done
get_review(id)                    -> pending | approved | changes_requested (+ comments)
create_task(title, body, parent)
attach(id, branch, report)
```

| Provider | Status mapping | Review signal | Access |
|---|---|---|---|
| file (`BACKLOG.md`, kept outside the slots) | `status:` line under each task | human edits status | orchestrator edits the file; workers never touch it |
| github | issue labels: `ready`, `in-progress`, `needs-review`, `changes-requested`, `approved`, `done` (task id = issue number) | per the `approval` setting: PR label, PR comment, or the issue label. PR review state is never used. | `gh issue`, `gh pr` |
| linear | workflow states or a status property | issue state set by human | Linear connector/MCP |
| trello | board columns | card moved by human | Trello connector/MCP |
| notion | database status property | status set by human | Notion connector/MCP |

Notes:
- The idle gate (`wait_for_work.py`) can read `file` backlogs directly and `github` through `gh`. For linear, trello and notion it can't, so it wakes the orchestrator every `idle.agent_poll_minutes` to check through the connector. Expect slightly more token use there.
- A `draft` status is ignored by the loop until a human sets `ready`.
- Add provider ids (repo, team, board, database) to the `backlog:` block in `orchestrator.yaml`.
- If a needed connector isn't available in the tool, say so and fall back to `file`.
- Human approval always comes from the human, never from the worker or orchestrator.
