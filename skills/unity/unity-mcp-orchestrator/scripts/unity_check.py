"""Compiles the project in the open Unity editor, runs tests, and prints one short report.

    python unity_check.py --edit FireTests WaterContactTests --play Swimming
    python unity_check.py --all            every test, including the slow ones
    python unity_check.py                  compile only

Run it from anywhere inside the Unity project, or pass --project. The project must be open in the editor with the MCP
server running over HTTP. Names are regular expressions matched against full test names.
Tests that are known to fail can be listed, one full name per line, in AIAgent/Tools/UnityCheck/known_failures.txt in the
project. They are then only counted, and every other failure is reported as new.
A run that gets stuck is stopped early: at once when a compile request blocks it, which also repeats the run, and otherwise
when one test makes no progress for a while.
Exit code: 0 = no new failure, 1 = new failure or compile error, 2 = the check itself did not finish.
"""

import argparse
import collections
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ElementTree
from pathlib import Path

KNOWN_FAILURES = "AIAgent/Tools/UnityCheck/known_failures.txt"
SERVER = os.environ.get("UNITY_MCP_URL", "http://127.0.0.1:8080/mcp")
CONNECT_TIMEOUT_SECONDS = 60
COMPILE_TIMEOUT_SECONDS = 300
# The editor cannot answer while one long test holds its main thread, so only a very long silence means trouble.
TEST_TIMEOUT_SECONDS = 2400
POLL_SECONDS = 2
# Time that one test may keep waiting. A test that keeps the editor busy is working, not stuck.
STUCK_SECONDS = 90
# Unity holds a compile back until EditMode tests end, and async code that needs the main thread waits for that compile.
BLOCKED_BY_COMPILE_SECONDS = 10
CANCEL_TIMEOUT_SECONDS = 180
MESSAGE_LENGTH = 500


# A test can compile or build assets itself, and the editor answers meanwhile. The answer then comes from inside the test's call.
WAIT_REASON_CODE = '''
if (new System.Diagnostics.StackTrace().ToString().Contains("UnityEngine.TestRunner.")) return "working";
return UnityEditor.EditorApplication.isCompiling ? "compile" : "unknown";
'''
# Lists the active test runs. Unity has no public way to do that.
RUNS_CODE = '''
var flags = System.Reflection.BindingFlags.Static | System.Reflection.BindingFlags.Instance |
            System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.NonPublic;
System.Type api = null, callbacks = null;
foreach (var assembly in System.AppDomain.CurrentDomain.GetAssemblies())
{
    api = api ?? assembly.GetType("UnityEditor.TestTools.TestRunner.Api.TestRunnerApi");
    callbacks = callbacks ?? assembly.GetType("UnityEditor.TestTools.TestRunner.Api.CallbacksDelegator");
}
var holder = api.GetProperty("m_testJobDataHolder", flags).GetValue(null);
var runs = (System.Array)holder.GetType().GetMethod("GetAllRunners").Invoke(holder, null);
'''
# Unity tells nobody about a cancelled run, so report it as failed. Otherwise the MCP server refuses to start another run.
CANCEL_CODE = RUNS_CODE + '''
foreach (var runner in runs)
{
    var data = runner.GetType().GetMethod("GetData", flags).Invoke(runner, null);
    string guid = (string)data.GetType().GetField("guid", flags).GetValue(data);
    api.GetMethod("CancelTestRun", flags).Invoke(null, new object[] { guid });
}
var delegator = callbacks.GetProperty("instance", flags).GetValue(null);
callbacks.GetMethod("RunFailed", flags).Invoke(delegator, new object[] { "Stopped, because the run was stuck." });
return true;
'''


class CheckError(Exception):
    pass


class BlockedByCompile(Exception):
    pass


class Editor:
    """Talks to one project's editor through the MCP server's HTTP endpoint."""

    def __init__(self, project):
        self._session = None
        self._id = 0
        self._instance = None
        self._send("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                                  "clientInfo": {"name": "unity-check", "version": "1"}})
        self._send("notifications/initialized", None)
        text = self._send("resources/read", {"uri": "mcpforunity://instances"})["contents"][0]["text"]
        ids = sorted(set(re.findall(rf'"({re.escape(project.name)}@\w+)"', text)))
        if len(ids) != 1:
            raise CheckError(f"Expected one open editor for {project.name}, found {len(ids)}.")
        self._instance = ids[0]
        self.log, self.results = self._find_files()

    def _find_files(self):
        """Asks the editor where it writes, because a launch option can move the log."""
        code = 'return UnityEngine.Application.consoleLogPath + "|" + UnityEngine.Application.persistentDataPath;'
        deadline = time.monotonic() + CONNECT_TIMEOUT_SECONDS
        while True:
            reply = self.call("execute_code", action="execute", code=code)
            if reply.get("success"):
                log, data = reply["data"]["result"].split("|")
                return Path(log), Path(data, "TestResults.xml")
            if time.monotonic() > deadline:
                raise CheckError(f"The editor does not answer: {reply.get('message') or reply.get('error')}")
            time.sleep(2)

    def call(self, tool, **arguments):
        result = self._send("tools/call", {"name": tool, "arguments": {**arguments, "unity_instance": self._instance}})
        payload = result.get("structuredContent")
        if payload is None:
            text = "".join(part.get("text", "") for part in result.get("content", []))
            try:
                payload = json.loads(text)
            except ValueError:
                payload = {"success": False, "message": text}
        return payload.get("result", payload)

    def evaluate(self, code, preamble=""):
        """Returns the result as text, or None without an answer."""
        try:
            reply = self.call("execute_code", action="execute", code=preamble + code)
        except (urllib.error.URLError, TimeoutError, CheckError):
            return None
        return str((reply.get("data") or {}).get("result")) if reply.get("success") else None

    def _send(self, method, parameters):
        message = {"jsonrpc": "2.0", "method": method}
        if parameters is not None:
            self._id += 1
            message.update(id=self._id, params=parameters)
        headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
        if self._session:
            headers["Mcp-Session-Id"] = self._session
        request = urllib.request.Request(SERVER, json.dumps(message).encode(), headers)
        with urllib.request.urlopen(request, timeout=180) as response:
            self._session = response.headers.get("Mcp-Session-Id", self._session)
            body = response.read().decode("utf-8", "replace")
        if parameters is None:
            return None
        for line in body.splitlines():
            line = line.removeprefix("data: ")
            if line.startswith("{"):
                reply = json.loads(line)
                if reply.get("id") == self._id:
                    if "error" in reply:
                        raise CheckError(reply["error"].get("message", "Unknown server error"))
                    return reply["result"]
        raise CheckError(f"The server sent no reply to {method}.")


def compile_scripts(editor):
    offset = editor.log.stat().st_size
    started = time.monotonic()
    editor.call("refresh_unity", compile="request", wait_for_ready=False)
    return wait_for_compile(editor, offset, started)


def wait_for_compile(editor, offset, started):
    while time.monotonic() - started < COMPILE_TIMEOUT_SECONDS:
        time.sleep(1)
        with editor.log.open("rb") as log:
            log.seek(offset)
            text = log.read().decode("utf-8", "replace")
        errors = sorted(set(re.findall(r"^(?:Assets|Packages)\S*.*error CS.*$", text, re.MULTILINE)))
        if errors:
            print(f"COMPILE FAILED, {len(errors)} errors")
            print("\n".join(error[:300] for error in errors[:30]))
            return False
        if "Domain Reload Profiling" in text:
            print(f"compiled in {time.monotonic() - started:.0f} s")
            return True
    raise CheckError("Unity did not finish compiling.")


def find_project(folder):
    for candidate in (folder, *folder.parents):
        if (candidate / "ProjectSettings/ProjectVersion.txt").exists():
            return candidate
    raise CheckError(f"{folder} is not inside a Unity project. Run this from the project or pass --project.")


def read_known_failures(project):
    path = project / KNOWN_FAILURES
    lines = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
    return {line.strip() for line in lines if line.strip() and line[0] != "#"}


def run_tests(editor, mode, names, known):
    offset = editor.log.stat().st_size
    try:
        return run_tests_once(editor, mode, names, known)
    except BlockedByCompile as blocked:
        print(f"{mode}: something asked Unity to compile during the run, which blocked {blocked}. Repeating the run.")
    if not wait_for_compile(editor, offset, time.monotonic()):
        return False
    try:
        return run_tests_once(editor, mode, names, known)
    except BlockedByCompile as blocked:
        raise CheckError(f"{mode}: a second compile request blocked {blocked}. Find out what keeps asking for it.")


def run_tests_once(editor, mode, names, known):
    results = editor.results
    previous = results.stat().st_mtime if results.exists() else 0
    arguments = {"mode": mode, "init_timeout": 120000}
    if names:
        arguments["group_names"] = names
    deadline = time.monotonic() + TEST_TIMEOUT_SECONDS
    # The editor can still be settling after a reload.
    while not (job := (editor.call("run_tests", **arguments).get("data") or {}).get("job_id")):
        if time.monotonic() > deadline:
            raise CheckError(f"{mode} tests did not start.")
        time.sleep(3)

    watch = ProgressWatch()
    while time.monotonic() < deadline:
        time.sleep(POLL_SECONDS)
        try:
            data = editor.call("get_test_job", job_id=job).get("data") or {}
        except (urllib.error.URLError, TimeoutError, CheckError):
            continue
        if data.get("status") in ("succeeded", "failed"):
            if data.get("error"):
                raise CheckError(f"{mode}: {data['error']}")
            break
        progress = data.get("progress") or {}
        waiting = watch.count_waiting_seconds(progress.get("current_test_full_name"))
        if waiting < BLOCKED_BY_COMPILE_SECONDS:
            continue
        reason = editor.evaluate(WAIT_REASON_CODE)
        if reason == "working":
            watch.restart()
        elif reason == "compile" and mode == "EditMode":
            cancel_tests(editor)
            raise BlockedByCompile(watch.test)
        elif reason and waiting >= STUCK_SECONDS:
            cancel_tests(editor)
            failures = "".join(f"\n  failed before that: {failure.get('full_name')}" for failure in progress.get("failures_so_far") or [])
            raise CheckError(f"{mode}: stopped, because {watch.test} made no progress for {waiting:.0f} s "
                             f"({progress.get('completed')} of {progress.get('total')} tests were done).{failures}")
    else:
        raise CheckError(f"{mode} tests did not finish.")

    for _ in range(20):
        if results.exists() and results.stat().st_mtime > previous:
            return report(mode, ElementTree.parse(results).getroot(), known)
        time.sleep(0.5)
    raise CheckError(f"Unity wrote no {mode} results.")


class ProgressWatch:
    """Counts how long one test keeps waiting. Time in which the editor did not answer is not waiting."""

    def __init__(self):
        self.test = None
        self._waiting = 0
        self._last_answer = 0

    def count_waiting_seconds(self, test):
        now = time.monotonic()
        if test and test == self.test:
            self._waiting += min(now - self._last_answer, 2 * POLL_SECONDS)
        else:
            self._waiting = 0
        self.test = test
        self._last_answer = now
        return self._waiting

    def restart(self):
        self._waiting = 0


def cancel_tests(editor):
    editor.call("execute_code", action="execute", code=CANCEL_CODE)
    deadline = time.monotonic() + CANCEL_TIMEOUT_SECONDS
    while time.monotonic() < deadline:
        time.sleep(1)
        # There is no answer while the editor reloads or a test keeps it busy.
        if editor.evaluate("return runs.Length;", RUNS_CODE) == "0":
            return
    raise CheckError(f"The test run did not end within {CANCEL_TIMEOUT_SECONDS} s after stopping it. Check the editor.")


def report(mode, root, known):
    cases = list(root.iter("test-case"))
    failed = [case for case in cases if case.get("result") == "Failed"]
    new = [case for case in failed if case.get("fullname") not in known]
    seconds = sum(float(case.get("duration", 0)) for case in cases)
    print(f"{mode}: {sum(case.get('result') == 'Passed' for case in cases)}/{len(cases)} passed, "
          f"{len(new)} new failures, {len(failed) - len(new)} known, {seconds:.0f} s in tests")
    for case in new:
        message = (case.findtext("failure/message") or "").strip()
        trace = re.findall(r"(?:Assets|Packages)[\\/]\S+\.cs:\d+", case.findtext("failure/stack-trace") or "")
        print(f"\nFAILED {case.get('fullname')}\n  {message[:MESSAGE_LENGTH]}\n  {trace[0] if trace else ''}")
    fixed = known & {case.get("fullname") for case in cases if case.get("result") == "Passed"}
    for name in sorted(fixed):
        print(f"now passes, remove from known_failures.txt if it stays so: {name}")
    slow = collections.Counter()
    for case in cases:
        slow[case.get("classname", "").rsplit(".", 1)[-1]] += float(case.get("duration", 0))
    print("slowest: " + ", ".join(f"{name} {total:.0f} s" for name, total in slow.most_common(8) if total >= 1))
    return not new


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--edit", nargs="+", metavar="NAME", help="EditMode tests to run")
    parser.add_argument("--play", nargs="+", metavar="NAME", help="PlayMode tests to run")
    parser.add_argument("--all", action="store_true", help="run every EditMode and PlayMode test")
    parser.add_argument("--no-compile", action="store_true", help="scripts are already compiled")
    parser.add_argument("--project", type=Path, default=Path.cwd(), help="Unity project folder (default: the current one)")
    options = parser.parse_args()
    started = time.monotonic()
    try:
        project = find_project(options.project.resolve())
        known = read_known_failures(project)
        editor = Editor(project)
        passed = options.no_compile or compile_scripts(editor)
        # Results of old assemblies would only mislead.
        if passed:
            for mode, names in (("EditMode", options.edit), ("PlayMode", options.play)):
                if options.all or names:
                    passed &= run_tests(editor, mode, None if options.all else names, known)
    except (CheckError, urllib.error.URLError, TimeoutError) as error:
        print(f"CHECK NOT FINISHED: {error}")
        return 2
    print(f"done in {time.monotonic() - started:.0f} s")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
