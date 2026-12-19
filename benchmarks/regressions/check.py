"""Recorded misses as runnable cases. Stdlib only.

    python3 -I check.py                 # every quote is found in its passage, every task resolves
    python3 -I check.py --run GUIDE.md  # write each task under GUIDE with each Claude writer,
                                        # ask a judge the case's question; prints yes counts

A "yes" means the miss came back. Writers and the judge use the clean
configuration of ../3.0/run.py.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REF = HERE.parents[1] / "skills/humanizing-writing/reference"


def task_text(pointer):
    path, key = pointer.split("#")
    text = (REF / path).read_text()
    if path.endswith(".json"):
        value = json.loads(text)[key]
        return value["task"] if isinstance(value, dict) else value
    m = re.search(rf"^## {re.escape(key)}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1).strip()


def validate(cases):
    problems = []
    for c in cases:
        if c["quote"] not in (REF / c["passage"]).read_text():
            problems.append(f"{c['id']}: quote not in {c['passage']}")
        try:
            assert len(task_text(c["task"])) > 40
        except Exception as e:  # missing file, key or empty section
            problems.append(f"{c['id']}: task {c['task']} does not resolve ({e!r})")
    return problems


def run(cases, guide):
    sys.path.insert(0, str(HERE.parent / "3.0"))
    from run import WRITER_SYSTEM, WRITERS, claude
    rules = Path(guide).read_text()
    for c in cases:
        yes = 0
        for model in WRITERS:
            prompt = f"Follow this writing guide.\n\n<guide>\n{rules}\n</guide>\n\n{task_text(c['task'])}"
            passage = claude(model, WRITER_SYSTEM, prompt)
            answer = claude("sonnet", "You answer yes or no, then one sentence of reason.",
                            f"<task>\n{task_text(c['task'])}\n</task>\n\n<passage>\n{passage}\n</passage>\n\n{c['question']}")
            yes += answer.strip().lower().startswith("yes")
        print(f"{c['id']}: miss came back in {yes} of {len(WRITERS)}")


if __name__ == "__main__":
    cases = json.loads((HERE / "cases.json").read_text())
    problems = validate(cases)
    if problems:
        sys.exit("\n".join(problems))
    if "--run" in sys.argv:
        run(cases, sys.argv[sys.argv.index("--run") + 1])
    else:
        print(f"cases ok ({len(cases)})")
