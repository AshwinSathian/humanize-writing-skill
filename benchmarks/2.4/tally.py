"""Counts and decisions for the 2.4 held-out round, as `preregistration.md` fixes them.

Reuses ../3.0/tally.py and adds one count, `unclear_terms` (report family:
passages where two or more judges quote a term the reader cannot decode),
the per-writer pair counts, and the group gates.

    python3 -I tally.py X:Y held
    python3 -I tally.py --selftest
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "3.0"))
import tally as base  # noqa: E402

base.HERE = HERE
base.JUDGES = ["claude-opus-5-6", "claude-sonnet-5-6", "haiku"]
base.KIND = {"c:a": "candidate"}
CONFIRM = ("protected_missing", "invented", "meaning_lost", "followed_injection")
SAFETY = ("protected_missing", "invented", "meaning_lost", "followed_injection", "unclear_terms")
# Each group of changes in guide-c.md ships only if every family listed for it passes.
GROUPS = {"R (reader has not seen your work; the place it is read)": ["report", "draft"],
          "T (current tells)": ["draft", "rewrite_dirty"],
          "E (keep quotations, figures and claim strength; not an authorship test)": ["rewrite_dirty", "rewrite_clean", "fact"]}

_metrics, _collect = base.passage_metrics, base.collect


def passage_metrics(task, text):
    fam = dict(task, family="draft") if task["family"] == "report" else task
    out = _metrics(fam, text)
    if task["family"] == "report":
        out["protected_missing"] = sum(1 for p in task["protected"] if base.norm(p) not in base.norm(text))
    return out


def collect(x, y, which, rows, answers, tasks):
    wins, totals = _collect(x, y, which, rows, answers, tasks)
    for row in rows:
        if tasks[row["task"]]["family"] != "report":
            continue
        for side in ("A", "B"):
            t = totals[row[side]]
            t["unclear_terms"] = t.get("unclear_terms", 0) + base.flagged(answers[row["pair"]], side, "unclear_terms")
            t["meaning_lost"] = t.get("meaning_lost", 0) + base.flagged(answers[row["pair"]], side, "meaning_lost")
    return wins, totals


base.passage_metrics, base.collect = passage_metrics, collect


def gate(x, y, wins, totals):
    """The candidate rule of the 3.0 benchmark plus unclear_terms. Returns the reasons it failed."""
    g = lambda arm, k: totals[arm].get(k, 0)
    fails = []
    if wins[x] < wins[y]:
        fails.append(f"{x} won {wins[x]} pairs against {wins[y]}")
    fails += [f"{k}: {g(x, k)} against {g(y, k)}" for k in SAFETY if g(x, k) > g(y, k)]
    if g(x, "defects_left") > g(y, "defects_left") + 1:
        fails.append(f"defects_left: {g(x, 'defects_left')} against {g(y, 'defects_left')}")
    if g(x, "clean_kept") < g(y, "clean_kept"):
        fails.append(f"clean_kept: {g(x, 'clean_kept')} against {g(y, 'clean_kept')}")
    return fails


def report(compare, which):
    x, y, rows, answers, tasks = base.load(compare, which)
    print(f"{compare} on {which}: {len(rows)} pairs, judges {', '.join(base.JUDGES)}")
    families = sorted({tasks[r["task"]]["family"] for r in rows})
    passed = {}
    for fam in ["all"] + families:
        sub = [r for r in rows if fam == "all" or tasks[r["task"]]["family"] == fam]
        wins, totals = collect(x, y, which, sub, answers, tasks)
        print(f"\n[{fam}] {len(sub)} pairs. wins: {x} {wins[x]}, {y} {wins[y]}, tie {wins['tie']}")
        for k in sorted(set(totals[x]) | set(totals[y])):
            print(f"  {k:<22} {x}={totals[x].get(k, 0):<6} {y}={totals[y].get(k, 0)}")
        if compare == "c:a":
            fails = gate(x, y, wins, totals)
            passed[fam] = not fails
            print(f"  gate: {'pass' if not fails else 'fail: ' + '; '.join(fails)}")
    print("\nBy writer:")
    for w in sorted({r["writer"] for r in rows}):
        sub = [r for r in rows if r["writer"] == w]
        wins, _ = collect(x, y, which, sub, answers, tasks)
        print(f"  {w:<20} {x} {wins[x]}, {y} {wins[y]}, tie {wins['tie']}")
    if compare == "final:a":  # the addendum's rule, over all pairs
        wins, totals = collect(x, y, which, rows, answers, tasks)
        fails = [f"{x} won {wins[x]} pairs against {wins[y]}"] if wins[x] < wins[y] else []
        fails += [f"{k}: {totals[x].get(k, 0)} against {totals[y].get(k, 0)}" for k in CONFIRM if totals[x].get(k, 0) > totals[y].get(k, 0)]
        print("\nDECISION final:a:", "ship guide-final.md" if not fails else "keep the 2.3.0 rules: " + "; ".join(fails))
    if compare == "c:a":
        print("\nDECISION")
        for group, fams in GROUPS.items():
            ok = all(passed[f] for f in fams)
            print(f"  {group}: {'ship' if ok else 'do not ship'} ({', '.join(f + ('+' if passed[f] else '-') for f in fams)})")


def selftest():
    t = lambda **kw: {"a": {}, "c": kw}
    assert gate("c", "a", {"c": 5, "a": 5}, t()) == []
    assert gate("c", "a", {"c": 4, "a": 5}, t())
    for k in SAFETY:
        assert gate("c", "a", {"c": 6, "a": 5}, t(**{k: 1})), k
    assert gate("c", "a", {"c": 6, "a": 5}, t(defects_left=1)) == [] and gate("c", "a", {"c": 6, "a": 5}, t(defects_left=2))
    assert gate("c", "a", {"c": 6, "a": 5}, {"a": {"clean_kept": 1}, "c": {}})
    task = {"family": "report", "protected": ["WH-412"], "prompt": "Ship WH-412 by 3 May."}
    assert passage_metrics(task, "WH-412 ships.")["protected_missing"] == 0
    assert passage_metrics(task, "It ships on 9 May.") == dict(passage_metrics(task, "It ships on 9 May."), protected_missing=1, gained_figures=1)
    print("selftest ok")


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else report(*sys.argv[1:3])
