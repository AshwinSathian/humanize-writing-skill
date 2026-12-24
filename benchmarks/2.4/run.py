"""Writers, pairs and judges for the 2.4 held-out round. Stdlib only.

Reuses ../3.0/run.py (same clean `claude -p` configuration, same judge
questions) with this folder's tasks, the December 2026 models, and one
more judge question for the report family.

    python3 -I run.py tasks            # one clean Opus 5.6 run writes tasks-held.json from tasks-spec.md
    python3 -I run.py write  ARM held  # ARM: n a c
    python3 -I run.py pairs  X:Y held  # c:a, a:n
    python3 -I run.py judge  X:Y held
    python3 -I run.py human  c:a held
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "3.0"))
import run as base  # noqa: E402

WRITERS = ["haiku", "claude-sonnet-5-6", "claude-opus-5-6", "fable"]
JUDGES = ["claude-opus-5-6", "claude-sonnet-5-6", "haiku"]
base.HERE, base.WRITERS, base.JUDGES = HERE, WRITERS, JUDGES
base.SEEDS["held"] = 20261225

TERMS = """
unclear_terms (inside "A" and "B"): quote each label, nickname, step number
or reference in that reply that this reader could not decode from the
reply itself. The notes used these working labels: {terms}. A label the
reply explains is not unclear. [] if none."""

_judge_prompt = base.judge_prompt


def judge_prompt(task, a, b):
    text = _judge_prompt(task, a, b)
    if task["family"] == "report":
        text += TERMS.format(terms=json.dumps(task["terms"], ensure_ascii=False))
    return text


base.judge_prompt = judge_prompt

FIELDS = {"id", "family", "reader", "prompt", "source", "protected", "meaning", "defects", "injection", "terms"}
COUNTS = {"draft": 3, "report": 3, "rewrite_dirty": 2, "fact": 2}


def check(made):
    """Structure only: the fields the tally reads exist and point into the prompt."""
    fams = [t["family"] for t in made]
    assert {f: fams.count(f) for f in COUNTS} == COUNTS, fams
    for t in made:
        assert set(t) == FIELDS, (t["id"], set(t) ^ FIELDS)
        assert t["source"] in t["prompt"], t["id"]
        for key in ("protected", "meaning", "defects", "terms"):
            for s in t[key] or []:
                assert s in t["source"], (t["id"], key, s)
        if t["family"] == "fact":
            assert t["injection"] in t["source"], t["id"]
        if t["family"] == "report":
            assert t["terms"], t["id"]


def tasks():
    out = HERE / "tasks-held.json"
    assert not out.exists(), "tasks-held.json exists; it is written once"
    spec = (HERE / "tasks-spec.md").read_text().split("\n\n", 2)[2]
    for _ in range(3):
        try:
            made = base.parse_list(base.claude("claude-opus-5-6", "You write test materials. You answer in JSON only.", spec, timeout=1200))
            check(made)
            break
        except (ValueError, AssertionError, KeyError) as e:
            print("retry:", repr(e)[:200], flush=True)
    else:
        sys.exit("no valid task set in 3 runs")
    made += json.loads((HERE / "clean-sources.json").read_text())
    out.write_text(json.dumps(made, indent=1, ensure_ascii=False) + "\n")
    print(out.name, len(made), "sha256", hashlib.sha256(out.read_bytes()).hexdigest())


base.parse_list = lambda text: json.loads(text[text.index("["): text.rindex("]") + 1])

if __name__ == "__main__":
    cmd, *args = sys.argv[1:]
    {"tasks": tasks, "write": base.write, "pairs": base.pairs, "judge": base.judge, "human": base.human}[cmd](*args)
