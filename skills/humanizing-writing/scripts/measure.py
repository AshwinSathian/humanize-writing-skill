#!/usr/bin/env python3
"""Descriptive prose metrics for comparing passages (stdlib only).

Usage:
    python3 scripts/measure.py a.md b.md          # one column per file
    python3 scripts/measure.py --json a.md        # machine-readable
    python3 scripts/measure.py --join s1.md s2.md # several files as one text
    python3 scripts/measure.py --against draft.md s1.md s2.md
                                                  # samples (joined) beside a draft
    python3 scripts/measure.py --diff source.md draft.md
                                                  # what a draft lost and gained
    python3 scripts/measure.py --selftest

Reports numbers, never a verdict. There is no "human" threshold in here
because no corpus in this repo could justify one: compare passages written
for the same prompt against each other, or a draft against the author's own
samples. English only. .html files are read as text with the tags removed.
"""
import html
import json
import re
import statistics
import sys

# ponytail: regex sentence splitter, fooled by "e.g." and decimals at line
# ends. Swap in a real tokenizer if the counts ever need to be exact.
TITLES = ("Dr", "Mr", "Mrs", "Ms", "St", "Prof")
SENTENCE_END = re.compile(
    r"(?<=[.!?])" + "".join(rf"(?<!\b{t}\.)" for t in TITLES) + r"[\"')\]]*\s+(?=[\"'(\[]*[A-Z0-9`])"
)
WORD = re.compile(r"[A-Za-z][A-Za-z'’-]*")

PATTERNS = {
    # "isn't X, it's Y" / "not X but Y" / "not just|only X"
    "negated_contrast": re.compile(
        r"\b(?:is|are|was|were|does|do|did)n['’]t\b[^.!?]{0,80}?[,;—.]\s*(?:it|they|that|this)(?:['’]s|['’]re| is| are)\b"
        r"|\bnot (?:just|only|merely|simply)\b"
        r"|\bnot\b[^.!?,;]{1,60}?,? but\b"
        r"|\bnot because\b",
        re.I,
    ),
    # ", underscoring its importance"
    "ing_tail": re.compile(r",\s+(?:\w+ly\s+)?\w{4,}ing\b[^.!?]*[.!?]", re.I),
    # short clause, colon, short clause: catches reveals and some honest uses
    "short_colon_clause": re.compile(r"\b[A-Z][^.!?:\n]{0,40}:\s+[a-zA-Z][^.!?\n]{0,60}[.!?]"),
    "stock_transition": re.compile(
        r"(?:^|(?<=[.!?]\s))(?:Moreover|Furthermore|Additionally|In conclusion|Overall|Ultimately),", re.M
    ),
    "nominalization": re.compile(r"\b\w{4,}(?:tion|sion|ment|ness|ity|ance|ence)s?\b", re.I),
}

# Counted per 1,000 words for a voice profile.
PERSON = {
    "first_singular": {"i", "me", "my", "mine", "myself", "i'm", "i've", "i'd", "i'll"},
    "first_plural": {"we", "us", "our", "ours", "ourselves", "we're", "we've", "we'd", "we'll"},
    "second": {"you", "your", "yours", "yourself", "yourselves", "you're", "you've", "you'd", "you'll"},
}
CONJUNCTION_START = re.compile(r"^[\"'(]*(?:And|But|Or|So|Yet)\b")
CONTRACTION = re.compile(r"\b[A-Za-z]+['’](?:s|t|re|ve|ll|d|m)\b")

# For --diff. Negation words and scope words whose loss can change a claim.
NEGATION = re.compile(r"\b(?:not|no|never|none|nor|cannot|without)\b|n['’]t\b", re.I)
SCOPE = re.compile(
    r"\b(?:all|every|each|any|most|many|some|few|several|only|always|usually|often|sometimes|rarely|"
    r"at least|at most|no more than|up to|about|around|roughly|approximately|nearly|almost|"
    r"may|might|could|can|likely|unlikely|probably|possibly|suggests?|appears?|seems?)\b",
    re.I,
)
NUMBER = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")
QUOTED = re.compile(r"\"([^\"\n]{3,})\"|“([^”\n]{3,})”|`([^`\n]+)`")
LINK = re.compile(r"https?://[^\s)>\]]*[^\s)>\].,;:!?]")
NAME = re.compile(r"\b[A-Z][A-Za-z0-9]*(?:[-.][A-Za-z0-9]+)*\b")


def read(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    if path.lower().endswith((".html", ".htm")):
        text = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", text)
        text = re.sub(r"(?i)</?(?:p|div|h\d|li|br|blockquote|pre|tr)\b[^>]*>", "\n\n", text)
        text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    return text


def split(text):
    paragraphs = [" ".join(p.split()) for p in re.split(r"\n\s*\n", text) if p.strip()]
    sentences = [s for p in paragraphs for s in SENTENCE_END.split(p) if s]
    return paragraphs, sentences


def measure(text):
    paragraphs, sentences = split(text)
    flat = "\n\n".join(paragraphs)  # undo hard wraps
    words = WORD.findall(text)
    lower = [w.lower().replace("’", "'") for w in words]
    n_words = max(len(words), 1)
    lengths = [len(WORD.findall(s)) for s in sentences] or [0]
    last_lengths = [len(WORD.findall(SENTENCE_END.split(p)[-1])) for p in paragraphs]
    mean = statistics.mean(lengths)

    def per_k(count):
        return round(1000 * count / n_words, 1)

    def share(values, test):
        return round(sum(1 for v in values if test(v)) / max(len(values), 1), 2)

    out = {
        "words": len(words),
        "sentences": len(sentences),
        "paragraphs": len(paragraphs),
        "sentence_len_mean": round(mean, 1),
        "sentence_len_median": statistics.median(lengths),
        "sentence_len_stdev": round(statistics.pstdev(lengths), 1),
        # stdev / mean: the spread that unslop's structure_scan calls burstiness
        "sentence_len_cv": round(statistics.pstdev(lengths) / mean, 2) if mean else 0,
        "sentence_share_le5_words": share(lengths, lambda n: n <= 5),
        "sentence_share_gt25_words": share(lengths, lambda n: n > 25),
        "sentence_share_ge30_words": share(lengths, lambda n: n >= 30),
        "sentence_share_gt40_words": share(lengths, lambda n: n > 40),
        "sentence_share_questions": share(sentences, lambda s: s.rstrip("\"')]").endswith("?")),
        "sentence_share_conjunction_start": share(sentences, lambda s: bool(CONJUNCTION_START.match(s))),
        "para_final_sentence_le8_words": sum(1 for n in last_lengths if n <= 8),
        "word_len_mean": round(statistics.mean(len(w) for w in words), 2) if words else 0,
        "word_share_ge10_chars": share(words, lambda w: len(w) >= 10),
        "and_per_1k": per_k(lower.count("and")),
        "commas_per_1k": per_k(text.count(",")),
        "semicolons_per_1k": per_k(text.count(";")),
        "colons_per_1k": per_k(len(re.findall(r":(?=\s)", text))),
        "parens_per_1k": per_k(text.count("(")),
        "dashes_per_1k": per_k(len(re.findall(r"—|\w –\s|\w --\s|\w -\s", text))),
        "contractions_per_1k": per_k(len(CONTRACTION.findall(text))),
    }
    for name, forms in PERSON.items():
        out[name + "_per_1k"] = per_k(sum(1 for w in lower if w in forms))
    for name, pattern in PATTERNS.items():
        out[name + "_per_1k"] = per_k(len(pattern.findall(flat)))
    return out


def names(text):
    """Capitalised tokens that are not the first word of a sentence."""
    found = set()
    for sentence in split(text)[1]:
        for i, m in enumerate(NAME.finditer(sentence)):
            if i == 0 and m.start() < 3:
                continue
            if m.group(0) not in TITLES:
                found.add(m.group(0))
    return found


def diff(source, draft):
    """What a draft lost from its source and what it has that the source lacks.

    Candidates for a person to check, not findings: "half" for "50%" shows as a
    lost and a gained figure, and a name the draft spells out may be fine.
    """
    src_numbers, dft_numbers = set(NUMBER.findall(source)), set(NUMBER.findall(draft))
    src_words = {w.lower() for w in WORD.findall(source)} | {n.lower() for n in names(source)}

    def quoted(text):
        return {next(g for g in m.groups() if g) for m in QUOTED.finditer(text)}

    def scope(text):
        return sorted({m.group(0).lower() for m in SCOPE.finditer(text)})

    flat_draft = " ".join(draft.split())
    return {
        "lost": {
            "figures": sorted(src_numbers - dft_numbers),
            "negations": [len(NEGATION.findall(source)), len(NEGATION.findall(draft))],
            "scope_words": sorted(set(scope(source)) - set(scope(draft))),
            "quoted_or_code": sorted(q for q in quoted(source) if " ".join(q.split()) not in flat_draft),
            "links": sorted(set(LINK.findall(source)) - set(LINK.findall(draft))),
        },
        "gained": {
            "figures": sorted(dft_numbers - src_numbers),
            "names": sorted(n for n in names(draft) if n.lower() not in src_words),
        },
    }


def selftest():
    slop = (
        "The cache isn't slow — it's doing exactly what we told it to. "
        "Moreover, it is not just fast but reliable, underscoring its importance. "
        "Small change. Big lever."
    )
    plain = "Hashing the full payload takes 40% of p99 latency. The key needs two fields (user ID and route)."
    a, b = measure(slop), measure(plain)
    assert a["sentences"] == 4 and b["sentences"] == 2, (a["sentences"], b["sentences"])
    assert a["negated_contrast_per_1k"] > 0 == b["negated_contrast_per_1k"]
    assert a["ing_tail_per_1k"] > 0 == b["ing_tail_per_1k"]
    assert a["stock_transition_per_1k"] > 0 and a["dashes_per_1k"] > 0
    assert a["sentence_share_le5_words"] == 0.5 and a["para_final_sentence_le8_words"] == 1
    assert b["parens_per_1k"] > 0 and b["dashes_per_1k"] == 0
    assert a["sentence_len_cv"] > b["sentence_len_cv"] >= 0

    v = measure("I think we're close. But you'd disagree? And so it goes, my friend.")
    assert v["sentence_share_questions"] == 0.33 and v["sentence_share_conjunction_start"] == 0.67
    assert v["first_singular_per_1k"] > 0 and v["first_plural_per_1k"] > 0 and v["second_per_1k"] > 0
    assert v["contractions_per_1k"] > 0

    source = (
        "The trial does not show that Drug X causes weight loss. Most of the 120 patients "
        "may have changed diet. See \"Section 4.2\" and https://example.org/trial."
    )
    draft = "Drug X causes weight loss in 140 patients, Dr. Rivera at Mercy Hospital found."
    d = diff(source, draft)
    assert d["lost"]["figures"] == ["120", "4.2"], d
    assert d["lost"]["negations"] == [1, 0], d
    assert {"most", "may"} <= set(d["lost"]["scope_words"]), d
    assert d["lost"]["quoted_or_code"] == ["Section 4.2"], d
    assert d["lost"]["links"] == ["https://example.org/trial"], d
    assert d["gained"]["figures"] == ["140"], d
    assert {"Rivera", "Mercy", "Hospital"} <= set(d["gained"]["names"]) and "Dr" not in d["gained"]["names"], d
    same = diff(source, source)
    assert not any(same["gained"].values()) and not same["lost"]["figures"], same
    assert measure(read.__doc__ or "x")["words"] >= 0
    print("selftest ok")


def table(results):
    keys = list(next(iter(results.values())))
    width = max(len(k) for k in keys)
    print(" " * width, *(p[-14:].rjust(14) for p in results))
    for key in keys:
        print(key.ljust(width), *(str(results[p][key]).rjust(14) for p in results))


def main(argv):
    if "--selftest" in argv:
        return selftest()
    paths = [a for a in argv if not a.startswith("--")]
    if not paths:
        sys.exit(__doc__)
    if "--diff" in argv:
        if len(paths) != 2:
            sys.exit("--diff takes a source and a draft")
        print(json.dumps(diff(read(paths[0]), read(paths[1])), indent=2))
        return
    if "--against" in argv:
        if len(paths) < 2:
            sys.exit("--against takes a draft and at least one sample")
        results = {"samples": measure("\n\n".join(read(p) for p in paths[1:])), paths[0]: measure(read(paths[0]))}
    elif "--join" in argv:
        results = {"joined": measure("\n\n".join(read(p) for p in paths))}
    else:
        results = {p: measure(read(p)) for p in paths}
    if "--json" in argv:
        print(json.dumps(results, indent=2))
        return
    table(results)


if __name__ == "__main__":
    main(sys.argv[1:])
