"""Check a BESTEP JSON set against the official L/R format.

Usage:
  python validate_mock.py raw/mocks/<date>.json            # full mock (MOCK_SPEC.md)
  python validate_mock.py --daily raw/sets/<date>.json     # daily mini set (same item types, fewer items)
"""
import collections, json, re, sys

CIRCLED = ["➊", "➋", "➌", "➍"]


def chart_errors(c):
    out = []
    if not isinstance(c, dict) or c.get("type") not in ("line", "bar", "pie", "table"):
        return ["chart.type must be line, bar, pie or table"]
    labels, series = c.get("labels") or [], c.get("series") or []
    if not c.get("title"):
        out.append("chart needs a title")
    if len(labels) < 2 or not series:
        out.append("chart needs at least 2 labels and 1 series")
    for s in series:
        vals = s.get("values") or []
        if len(vals) != len(labels):
            out.append(f"chart series {s.get('name')!r}: {len(vals)} values for {len(labels)} labels")
        if any(not isinstance(v, (int, float)) or v < 0 for v in vals):
            out.append(f"chart series {s.get('name')!r}: values must be numbers >= 0")
    if c.get("type") == "pie" and len(series) != 1:
        out.append("pie chart takes exactly 1 series")
    return out


def table_errors(t):
    if not t.get("headers") or not t.get("rows") or any(len(r) != len(t["headers"]) for r in t["rows"]):
        return ["table rows must match headers"]
    return []


def has_graphic(g):
    return bool(g.get("chart") or g.get("table"))


def main(path, daily=False):
    s = json.load(open(path, encoding="utf-8"))
    errs = []
    err = errs.append

    need_top = ("date", "theme", "listening", "reading") if daily else ("type", "id", "date", "theme", "listening", "reading")
    for k in need_top:
        if k not in s:
            err(f"missing top-level field: {k}")
    if not daily and s.get("type") != "mock":
        err('type must be "mock"')
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(s.get("date", ""))):
        err("date must be YYYY-MM-DD")

    ids = collections.Counter()
    letters = collections.Counter()

    def questions(sec):
        return [(g, q) for g in s.get(sec, []) for q in g.get("questions", [])]

    def groups(sec, part):
        return [g for g in s.get(sec, []) if g.get("part") == part]

    if daily:
        want = {"listening": {1: 3, 2: 3, 3: 3}, "reading": {1: (1, 2), 2: (4, 6), 3: 5}}
    else:
        want = {"listening": {1: 10, 2: 10, 3: 15}, "reading": {1: 5, 2: 15, 3: 15}}

    for sec in ("listening", "reading"):
        qs = questions(sec)
        parts = collections.Counter(g["part"] for g, _ in qs)
        for p, n in want[sec].items():
            ok = parts.get(p, 0) in (range(n[0], n[1] + 1) if isinstance(n, tuple) else (n,))
            if not ok:
                err(f"{sec} Part {p}: {parts.get(p, 0)} questions, need {n}")
        if not daily and len(qs) != 35:
            err(f"{sec}: {len(qs)} questions, need 35")
        for g, q in qs:
            qid = q.get("id", "?")
            ids[qid] += 1
            opts, ans = q.get("options", []), q.get("answer", [])
            if not q.get("explain"):
                err(f"{qid}: missing explain")
            if not ans or any(not isinstance(i, int) or i < 0 or i >= len(opts) for i in ans) or len(set(ans)) != len(ans):
                err(f"{qid}: bad answer {ans} for {len(opts)} options")
            if len(ans) == 2 and len(opts) != 5:
                err(f"{qid}: choose-two needs 5 options")
            if len(ans) == 1 and g.get("kind") != "matching":
                letters[ans[0]] += 1
            p = g["part"]
            if sec == "listening":
                audio = g.get("audio") or []
                if not audio or any(not a.get("t") or a.get("s") not in ("M", "W", "N") for a in audio):
                    err(f"{qid}: bad audio lines")
                if p == 1 and (len(opts) != 3 or q.get("prompt")):
                    err(f"{qid}: Part 1 needs 3 options and empty prompt")
                if p == 2:
                    if len(opts) not in (3, 4):
                        err(f"{qid}: Part 2 needs 3 or 4 options")
                    if q.get("prompt") or not (audio and audio[-1].get("s") == "N" and audio[-1]["t"].startswith("Question:")):
                        err(f"{qid}: Part 2 question is spoken: empty prompt, last audio line N 'Question: ...'")
                if p == 3 and len(ans) == 1 and len(opts) != 4:
                    err(f"{qid}: Part 3 single answer needs 4 options")
                if p == 3 and not q.get("prompt"):
                    err(f"{qid}: Part 3 needs a printed prompt")
            else:
                if p == 1 and ("______" not in q.get("prompt", "") or len(opts) != 4):
                    err(f"{qid}: vocabulary needs ______ blank and 4 options")
                if p >= 2 and not g.get("passage"):
                    err(f"{qid}: Part {p} group needs passage")
                if p >= 2 and g.get("kind") != "matching" and len(ans) == 1 and len(opts) != 4:
                    err(f"{qid}: reading Part {p} needs 4 options")

    # graphics
    for g in s.get("reading", []):
        if g.get("chart"):
            errs.extend(f"{g.get('id')}: {e}" for e in chart_errors(g["chart"]))
        if g.get("table"):
            errs.extend(f"{g.get('id')}: {e}" for e in table_errors(g["table"]))

    # listening structure
    l2 = {len(q["options"]) for g, q in questions("listening") if g["part"] == 2}
    if not daily and l2 != {3, 4}:
        err(f"listening Part 2 must mix 3- and 4-option questions (got {sorted(l2)})")
    l3_two = sum(len(q["answer"]) == 2 for g, q in questions("listening") if g["part"] == 3)
    if l3_two < (1 if daily else 2):
        err("listening Part 3 needs choose-two questions")
    for g in groups("listening", 3):
        if not 2 <= len(g.get("questions", [])) <= (3 if daily else 4):
            err(f"{g.get('id')}: listening Part 3 sets have 2-4 questions")

    # reading Part 2: sets of 2-4, some charts
    r2 = groups("reading", 2)
    if any(not 2 <= len(g.get("questions", [])) <= 4 for g in r2):
        err("reading Part 2: each text or chart has 2-4 questions")
    need_r2_graphics = 1 if daily else 2
    if sum(has_graphic(g) for g in r2) < need_r2_graphics:
        err(f"reading Part 2 needs at least {need_r2_graphics} chart/table set(s)")
    if not daily and len(r2) != 5:
        err("reading Part 2 needs 5 sets")

    # reading Part 3: long passages with chart item + matching
    r3 = groups("reading", 3)
    matching = [g for g in r3 if g.get("kind") == "matching"]
    longs = [g for g in r3 if g.get("kind") != "matching"]
    for g in matching:
        hs, qs = g.get("headings") or [], g.get("questions", [])
        if len(hs) != 6 or len(qs) != 5:
            err(f"{g.get('id')}: matching needs 6 headings and 5 questions")
        if any(q.get("options") != hs or len(q.get("answer", [])) != 1 for q in qs):
            err(f"{g.get('id')}: each matching question uses the 6 headings as options, 1 answer")
        if len({q["answer"][0] for q in qs if q.get("answer")}) != len(qs):
            err(f"{g.get('id')}: matching answers must all differ")
        if sum(re.fullmatch(r"[1-5]\.", p.strip()) is not None for p in g.get("passage", [])) != 5:
            err(f"{g.get('id')}: matching passage needs paragraph markers 1. to 5.")
    for g in longs:
        if len(g.get("questions", [])) != 5:
            err(f"{g.get('id')}: long passage needs 5 questions")
        if not any(len(q["answer"]) == 2 for q in g.get("questions", [])):
            err(f"{g.get('id')}: long passage needs a choose-two question")
    chart_longs = [g for g in longs if has_graphic(g)]
    for g in chart_longs:
        text = " ".join(g.get("passage", []))
        if not all(c in text for c in CIRCLED) or not any(q.get("options") == CIRCLED for q in g["questions"]):
            err(f"{g.get('id')}: chart passage needs sentences marked ➊-➍ and a question with options ➊ ➋ ➌ ➍")
    if daily:
        if len(r3) != 1 or not (matching or chart_longs):
            err("daily reading Part 3: one set, either a matching passage or a long passage with a chart")
    else:
        if len(longs) != 2 or len(matching) != 1:
            err("reading Part 3 needs 2 long passages and 1 matching passage")
        if not chart_longs:
            err("reading Part 3 needs a long passage with a chart (圖文整合)")

    for qid, n in ids.items():
        if n > 1:
            err(f"duplicate question id {qid}")
    total = sum(letters.values())
    if not daily:
        for i in range(3):
            if total and letters[i] / total < 0.12:
                err(f"answer letter {'ABC'[i]} is too rare ({letters[i]}/{total}); spread answers out")

    if errs:
        print("INVALID")
        print("\n".join(errs))
        sys.exit(1)
    nl, nr = len(questions("listening")), len(questions("reading"))
    print(f"OK {s.get('id') or s['date']}: {nl} listening + {nr} reading")


if __name__ == "__main__":
    args = sys.argv[1:]
    main(args[-1], daily="--daily" in args)
