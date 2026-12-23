# Proof publishing

Workers save proof under `.orchestrator-proof/<task-id>/` inside the slot (excluded locally
through `.git/info/exclude`) and must publish it where the reviewer can see it.

| Method | Good for | Caveat |
|---|---|---|
| `proof-branch` (default) | Images and text | Commit to an orphan branch `agent-proof` under `<task-id>/` and link or embed via blob URLs in the PR. Videos show as download links, not inline players. Clean the branch up occasionally. |
| `commit` | Small text or screenshots | Merges into main with the task. Avoid for video, and for large-asset repos. |
| `tracker` | Non-GitHub backlogs | Needs the tracker's upload API available to the worker. |
| `human` | Videos you want inline | The worker saves files and lists their paths in the report; the human drags them into the PR. |

`gh` cannot upload attachments the way dragging a file into the browser does, which is why
the proof branch is the default for GitHub.

Honesty rule: proof must be produced by actually running or observing the change. Anything
that could not be checked goes under "Not verified".
