"""How often an installed skill is invoked. Stdlib only.

    python3 -I trigger.py PLUGIN_DIR MODEL OUT.json

Runs each prompt in prompts.json once through `claude -p` with no settings
sources or MCP servers, the skill loaded from PLUGIN_DIR as a plugin, and
only the Skill tool allowed, then records whether the model called
humanizing-writing. Invocation is read from the event stream, never from
the reply.
"""
import concurrent.futures as cf
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def invoked(plugin_dir, model, prompt):
    with tempfile.TemporaryDirectory() as empty:
        r = subprocess.run(
            ["claude", "-p", "--model", model, "--setting-sources", "", "--strict-mcp-config",
             "--no-session-persistence", "--plugin-dir", plugin_dir, "--tools", "Skill",
             "--output-format", "stream-json", "--verbose", prompt],
            cwd=empty, capture_output=True, text=True, timeout=600, stdin=subprocess.DEVNULL)
    loaded = called = False
    for line in r.stdout.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "system" and e.get("subtype") == "init":
            loaded = any("humanizing-writing" in s for s in e.get("skills", []))
        if e.get("type") == "assistant":
            for c in e["message"]["content"]:
                if c.get("type") == "tool_use" and c["name"] == "Skill" and "humanizing-writing" in json.dumps(c["input"]):
                    called = True
    if not loaded:
        raise RuntimeError("skill not loaded: " + r.stderr[-300:])
    return called


if __name__ == "__main__":
    plugin_dir, model, out = sys.argv[1:4]
    prompts = json.loads((HERE / "prompts.json").read_text())
    jobs = [(k, p) for k in ("should", "should_not") for p in prompts[k]]
    with cf.ThreadPoolExecutor(6) as ex:
        results = list(ex.map(lambda kp: invoked(plugin_dir, model, kp[1]), jobs))
    rows = [{"kind": k, "prompt": p, "invoked": v} for (k, p), v in zip(jobs, results)]
    Path(out).write_text(json.dumps(rows, indent=1) + "\n")
    for k in ("should", "should_not"):
        print(model, k, sum(r["invoked"] for r in rows if r["kind"] == k), "of", sum(1 for r in rows if r["kind"] == k))
