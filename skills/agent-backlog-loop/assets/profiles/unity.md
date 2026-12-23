## PROJECT RULES (Unity)

- A Unity editor is open on this project. Never close it. Never delete `Library/`, `Temp/`,
  `Logs/` or `Obj/`, and never run `git clean -x`. Do not start a second Unity instance on
  this project.
- Engine noise you may revert at preflight (unless the task intentionally changes them):
  `Packages/packages-lock.json`, `ProjectSettings/ProjectVersion.txt`, `*.csproj`, `*.sln`,
  `UserSettings/`.
- Switching branches makes the open editor reimport. That is expected and can take a while.
  Wait for it before judging compile state.
- Batch-mode runs (`-batchmode -runTests`) fail while the editor has the project open.
  Verify through the open editor if a bridge or MCP package is available (Test Runner,
  play mode, Game view screenshots). Otherwise list the check under "Not verified".
- Good proof here: Game view screenshots before/after, a short play-mode capture,
  EditMode/PlayMode test results, console or log excerpts, diffs of serialized data.
