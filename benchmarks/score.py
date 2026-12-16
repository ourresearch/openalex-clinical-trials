#!/usr/bin/env python3
"""Recount the numbers in docs/ from the files in this repository, and check the crosswalks.

usage: python3 benchmarks/score.py        (Python 3.8 or later, standard library only, about a second)

Stops with a message at the first thing that doesn't hold. benchmarks/README.md says which numbers can't be recounted from here."""
import collections
import csv
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA, CROSS = HERE / "data", HERE.parent / "crosswalks"
sys.path.insert(0, str(HERE))
import score_fit  # noqa: E402


def rows(path, delimiter=","):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def need(ok, message):
    if not ok:
        sys.exit(f"✗ {message}")


def once(rs, keys, name):
    """No row twice, or a count would be wrong."""
    twice = [k for k, n in collections.Counter(tuple(r[x] for x in keys) for r in rs).items() if n > 1]
    need(not twice, f"{name}: more than one row for {twice[:3]}")
    return rs


def pct(a, b):
    return f"{a:,} of {b:,} ({100 * a / b:.1f}%)" if b else "none"


def check_crosswalks():
    """Every status or type given to a word is on our list, and the CSV says what the JSON says, word by word."""
    print("Crosswalks")
    for name, field, key, same in (("trial-statuses", "status", "registry", ("status", "match", "could_be", "records", "note")),
                                   ("intervention-types", "type", "list", ("type", "nearest", "match", "note"))):
        d = json.loads((CROSS / f"{name}.json").read_text(encoding="utf-8"))
        ids = {v["id"].rsplit("/", 1)[1] for v in d["values"]}
        text = lambda v: " ".join(v) if isinstance(v, list) else "" if v is None else str(v)  # noqa: E731
        js = {(slug if key == "registry" else r["name"], w): tuple(text(m[k]) for k in same) for slug, r in d["registries"].items() for w, m in r["words"].items()}
        table = [r for r in rows(CROSS / f"{name}.csv") if r.get("kind") != "standard"]
        once(table, (key, "their_word"), f"{name}.csv")
        table = {(r[key], r["their_word"]): tuple(r[k] for k in same) for r in table if r["their_word"] or (r[key], "") in js}
        need(table == js, f"{name}: the CSV and the JSON differ at {sorted(k for k in table.keys() | js.keys() if table.get(k) != js.get(k))[:3]}")
        at = [i for i, k in enumerate(same) if k in ("status", "type", "nearest", "could_be")]
        used = {x for m in js.values() for i in at for x in m[i].split()}
        need(used <= ids, f"{name}: not on the list: {sorted(used - ids)}")
        if "standards" in d:   # the other standards' terms: the same in both files, and only our values
            std = {(n, w["term"]): (text(w.get("id")), text(w["match"])) for n, ws in d["standards"].items() for w in ws}
            need(std == {(r["list"], r["their_word"]): (r["nearest"], r["match"]) for r in rows(CROSS / f"{name}.csv") if r["kind"] == "standard"}, f"{name}: the standards differ")
            need({v[0] for v in std.values()} - {""} <= ids, f"{name}: a standard's term leads to a value that isn't on the list")
        given = sum(1 for m in js.values() if m[0])
        print(f"  {name}: {len(ids)} values; {len(js)} words from {len({k[0] for k in js})} registries; {given} of them give a {field}, the other {len(js) - given} give none")


def statuses():
    print("\nTrial statuses")
    table = rows(CROSS / "trial-statuses.csv")
    ct = {r["their_word"]: int(r["records"]) for r in table if r["registry"] == "clinicaltrials_gov" and r["status"]}
    total = sum(ct.values())
    print(f"  ClinicalTrials.gov trials with a current status: {total:,}")
    for w, n in ct.items():
        print(f"    {w:26} {100 * n / total:5.1f}%")
    for dated, strict in ((True, False), (True, True), (False, False), (False, True)):
        how = ["no exception for recruiting by invitation"] * strict + ["no British statuses from dates"] * (not dated)
        print(f"  How well each list fits{': ' + ', '.join(how) if how else ''}")
        score_fit.main(CROSS / "trial-statuses.csv", DATA / "trial-statuses/standards.csv", strict, not dated)
    for r in rows(DATA / "trial-statuses/agreement.csv"):
        n = int(r["trials_also_at_clinicaltrials_gov"]) - int(r["unknown"])
        for word, theirs in (("Completed", "completed"), ("No longer recruiting", "active_not_recruiting"), ("No longer recruiting", "recruiting")):
            if r["raw_value"] == word:
                print(f"  ISRCTN says {word}; on ClinicalTrials.gov it is {theirs.replace('_', ' ')}: {pct(int(r[theirs]), n)}")


def types():
    print("\nTreatment types")
    kind = {r["their_word"]: r["type"] for r in rows(CROSS / "intervention-types.csv") if r["list"] == "ISRCTN" and r["type"] not in ("", "other")}
    ct = {r["their_word"]: r["type"] for r in rows(CROSS / "intervention-types.csv") if r["list"] == "ClinicalTrials.gov"}
    n, hit, every = collections.Counter(), collections.Counter(), 0
    for r in rows(DATA / "intervention-types/isrctn-vs-ctgov-same-trial.tsv", "\t"):
        every += int(r["n"])
        if r["isrctn_type"] in kind:
            n[r["isrctn_type"]] += int(r["n"])
            hit[r["isrctn_type"]] += int(r["n"]) if kind[r["isrctn_type"]] in {ct.get(x) for x in r["ct"].split("+")} else 0
    print(f"  trials in both ISRCTN and ClinicalTrials.gov: {every:,}")
    print(f"  ISRCTN names a kind, and at least one treatment on ClinicalTrials.gov has it: {pct(sum(hit.values()), sum(n.values()))}")
    for k in kind:
        print(f"    {k:20} {pct(hit[k], n[k])}")
    m11 = {r["ctgov_type"]: r["ich_m11_type"] for r in rows(DATA / "intervention-types/ctgov-to-ich-m11.tsv", "\t")}
    sets = [(r["ctgov_types"].split("+"), int(r["trials"])) for r in rows(DATA / "intervention-types/ctgov-type-sets.tsv", "\t")]
    every = sum(k for _, k in sets)
    need(all(x in m11 for s, _ in sets for x in s), "ctgov-type-sets.tsv has a type that ctgov-to-ich-m11.tsv doesn't")
    print(f"  with ICH M11's list, interventional trials with no type at all: {pct(sum(k for s, k in sets if not any(m11[x] for x in s)), every)}")
    print(f"    and if Other were added to it: {pct(sum(k for s, k in sets if not any(m11[x] or x == 'OTHER' for x in s)), every)}")


def spread(k, n, z=1.96):
    """The 95% range of a share (Wilson)."""
    p, d = k / n, 1 + z * z / n
    mid, half = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return f"{100 * (mid - half):.1f}-{100 * (mid + half):.1f}%"


def linking():
    print("\nPapers that report a trial's results")
    g = DATA / "linking"
    full, whole = "full text only", lambda mine: sum(int(r["pairs"]) for r in mine)
    rs = once(rows(g / "verdicts.csv"), ("registration_number", "work_id"), "linking/verdicts.csv")
    for r in rs:   # every yes and no follows from the rules in docs/linking-papers.md
        kind, p = r["found_by"], float(r["model_probability"])
        never = kind in ("a review, letter or the like", "cites the registry's record only") or r["model_answer"] == "no answer"
        yes = not never and p >= (0.8 if kind.startswith(full) else 0.5)
        need(yes == (r["reports_results"] == "yes"), f"linking/verdicts.csv: {r['registration_number']} and {r['work_id']} don't follow the rules")
    groups = rows(g / "groups.csv")
    yeses, noes = [r for r in groups if r["reports_results"] == "yes"], [r for r in groups if r["reports_results"] == "no"]
    need(all(r["linked"] == "yes" for r in yeses), "linking/groups.csv: a yes that isn't linked")
    for r in groups:
        need(int(r["judged"]) == 0 or abs(int(r["pairs"]) * int(r["judged_results"]) / int(r["judged"]) - int(r["estimated_results"])) <= 1, f"linking/groups.csv: {r} doesn't add up")

    def agreed(mine):
        k, n = sum(r["judge_verdict"] == "results" for r in mine), sum(r["judge_verdict"] not in ("can't tell", "no answer") for r in mine)
        return k, n, f"judge agreed on {pct(k, n)}, range {spread(k, n)}, and couldn't decide {len(mine) - n}"

    right = 0
    for kind in ("one number, a trial report by type", "one number", "several numbers", "listed by the registry only", full):
        size = whole(r for r in yeses if r["found_by"].startswith(kind) and (kind == full or r["found_by"] == kind))
        k, n, say = agreed([r for r in rs if r["found_by"] == kind and (r["reports_results"], r["drawn"], r["after_the_rule_was_fixed"]) == ("yes", "random", "yes")])
        right += size * k / n
        print(f"  yes, {kind}: {size:,} links; {say}")
    print(f"  yes, all together, each kind weighted by its size: {100 * right / whole(yeses):.1f}% of {whole(yeses):,}")
    print(f"  yes, full text only, registry not loaded: {agreed([r for r in rs if r['found_by'] == full + ', registry not loaded' and r['reports_results'] == 'yes'])[2]}")

    missed = lambda mine: sum(int(r["estimated_results"]) for r in mine)  # noqa: E731
    linked, review = [r for r in noes if r["linked"] == "yes"], "a review, letter or the like"
    part = {review: "a review, letter or the like", "one number, tagged as a protocol": "a protocol, or older than the trial", "one number, a protocol by title": "a protocol, or older than the trial",
            "dated before the trial": "a protocol, or older than the trial", "one number": "outside the full text, the model says no", "several numbers": "outside the full text, the model says no",
            "one number, a trial report by type": "outside the full text, the model says no", "cites the registry's record only": "only through the registry", "listed by the registry only": "only through the registry"}
    for name in dict.fromkeys([*part.values(), full, full + ", registry not loaded"]):
        mine = [r for r in linked if part.get(r["found_by"], r["found_by"]) == name]
        print(f"  no, {name}: {whole(mine):,} links, about {missed(mine):,} ({100 * missed(mine) / whole(mine):.1f}%) report results; {sum({(r['found_by'], r['model_answer'], r['model_probability']): int(r['judged']) for r in mine}.values())} judged")
    rest = [r for r in linked if r["found_by"] != review]
    for name, mine in (("without reviews, letters and the like", rest), ("all together", linked)):
        print(f"  no, {name}: {whole(mine):,} links, about {missed(mine):,} ({100 * missed(mine) / whole(mine):.1f}%) report results")
    print(f"  a yes goes to {100 * missed(yeses) / (missed(yeses) + missed(noes)):.0f}% of the results papers among the pairs we looked at")

    hand = once(rows(g / "hand_search.csv"), ("registration_number",), "linking/hand_search.csv")
    found, none = [r for r in hand if r["people_found"] == "paper"], [r for r in hand if r["people_found"] == "none"]
    says, some = collections.Counter(r["openalex_says"] for r in found), lambda mine: sum(int(r["results_papers_in_openalex"]) > 0 for r in mine)
    print(f"  against people's searches, {len(hand):,} trials: they found a paper for {len(found):,}; we have a results paper for {pct(some(found), len(found))} of those")
    print(f"    their paper is results of the right trial for {pct(says['results'], len(found))}; linked, but not as results, {says['linked, not results']};"
          f" not linked {says['not linked']}, not in OpenAlex {says['not in OpenAlex']}")
    print(f"    they found nothing for {len(none)}; we have a results paper for {some(none)}, the first one out after they stopped searching for"
          f" {sum(r['first_results_paper_in_openalex'] > r['searched_until'] for r in none if r['first_results_paper_in_openalex'])}")


def grouping():
    print("\nGrouping registrations into trials")
    g = DATA / "grouping"
    pair = ("record_1", "record_2")
    rs = once(rows(g / "hand_check_isrctn.csv"), ("sample", "isrctn", "clinicaltrials_gov"), "hand_check_isrctn.csv")
    for s, label in (("1", "the first rule"), ("2", "the stricter rule")):
        mine = [r for r in rs if r["sample"] == s]
        print(f"  joins by printed number, read by hand, {label}: {sum(r['same_trial'] == 'yes' for r in mine)} of {len(mine)} right")

    hand = {(r["test"], r["record"]): r for r in once(rows(g / "read_by_hand.csv"), ("test", "record"), "read_by_hand.csv")}
    rs = once(rows(g / "shared_code_vs_printed.csv"), ("isrctn",), "shared_code_vs_printed.csv")
    other = [r for r in rs if r["printed_number_agrees"] != "yes"]
    need(all(("protocol code", "isrctn:" + r["isrctn"]) in hand for r in other), "a protocol-code join that differs from the printed number wasn't read")
    right = sum(hand[("protocol code", "isrctn:" + r["isrctn"])]["join_is_right"] == "yes" for r in other)
    print(f"  joins by protocol code, British records: {len(rs) - len(other)} of {len(rs)} lead to the printed number; of the other {len(other)}, read by hand, {right} are right")
    c = collections.Counter((r["reviewer_verdict"], r["confidence"]) for r in once(rows(g / "shared_code_joins.csv"), pair, "shared_code_joins.csv"))
    print(f"  joins by protocol code, Canada and Taiwan: the model says the same, with high confidence, for {c[('same', 'high')]} of {sum(c.values())}, and with medium confidence for {c[('same', 'medium')]}")

    second = {tuple(r[k] for k in pair): r for r in rows(g / "second_reader.csv") if r["drawn_as"].startswith("known")}
    for rubric in ("ISRCTN with ClinicalTrials.gov", "any two registries"):
        known = [r for r in rows(g / "reviewer_known_answers.csv") if r["rubric"] == rubric]
        once(known, pair + ("known_answer",), "reviewer_known_answers.csv")
        print(f"  the first model on known answers, {rubric}:")
        for (truth, verdict), k in sorted(collections.Counter((r["known_answer"], r["verdict"] + ", " + r["confidence"]) for r in known).items()):
            print(f"    reference {truth:10} called {verdict:18} {k}")
        medium = [r for r in known if r["known_answer"] == "same" and (r["verdict"], r["confidence"]) == ("same", "medium") and tuple(r[k] for k in pair) in second]
        if medium:
            yes = sum((second[tuple(r[k] for k in pair)]["second_reader_verdict"], second[tuple(r[k] for k in pair)]["confidence"]) == ("same", "high") for r in medium)
            print(f"    the second model on the {len(medium)} of the same trial that the first called the same with medium confidence: the same, with high confidence, for {yes}")
    for k, label in (("known same", "of one trial"), ("known different", "of different trials")):
        s = [r for r in second.values() if r["drawn_as"] == k]
        print(f"  the second model alone, pairs {label}: the same, with high confidence, for {sum((r['second_reader_verdict'], r['confidence']) == ('same', 'high') for r in s)} of {len(s)}")

    rs = once(rows(g / "screen.csv"), pair, "screen.csv")
    sure = [r for r in rs if (r["reviewer_verdict"], r["confidence"]) == ("same", "high")]
    near = [r for r in rs if r["drawn_as"] == "near title"]
    print(f"  the small model: keeps {sum(r['screen_lets_through'] == 'yes' for r in sure)} of {len(sure)} pairs the first model is sure are the same; "
          f"drops {sum(r['screen_lets_through'] == 'no' for r in near)} of {len(near)} random near titles")

    rs = once(rows(g / "blind_test.csv"), ("record",), "blind_test.csv")
    for label, mine in (("all", rs), ("the random ones", [r for r in rs if r["drawn_as"] == "random"]), ("chosen for a look-alike", [r for r in rs if r["drawn_as"] != "random"])):
        c = collections.Counter("printed" if r["joined_trial"] and r["joined_trial"] == r["printed_trial"] else "another" if r["joined_trial"] else r["outcome"] for r in mine)
        print(f"  blind test, {label}: {len(mine)} records; joined the trial they print {c['printed']}, joined another {c['another']}, wait {c['waits']}, start a trial of their own {c['new trial']}")
    other = [r for r in rs if r["joined_trial"] and r["joined_trial"] != r["printed_trial"]]
    need(all(("blind test", r["record"]) in hand for r in other), "a blind-test join to another trial wasn't read")
    alone = [r for r in rs if r["outcome"] == "new trial"]
    need(all(("blind test", r["record"]) in hand for r in alone), "a blind-test record that starts a trial of its own wasn't read")
    held = [r for r in alone if hand[("blind test", r["record"])]["right_trial"]]
    print(f"    of the {len(alone)} that start a trial of their own, {len(held)} have their trial on ClinicalTrials.gov already (read by hand)")
    for r in other:
        h = hand[("blind test", r["record"])]
        need(h["joined_trial"] == r["joined_trial"] and h["printed_trial"] == r["printed_trial"], f"read_by_hand.csv and blind_test.csv differ on {r['record']}")
        print(f"    {r['record']} joined {r['joined_trial']}, prints {r['printed_trial']}: the join is {'right' if h['join_is_right'] == 'yes' else 'wrong'}")
    rs = once(rows(g / "duplicate_checks.csv"), ("record",), "duplicate_checks.csv")
    by = collections.defaultdict(list)
    for r in rs:
        by[r["registry"]].append(r)
    print("  duplicate checks, records that would start a trial and are already held:",
          ", ".join(f"{k} {sum(bool(r['trial_already_held']) for r in v)} of {len(v)}" for k, v in by.items()))
    rs = once(rows(g / "no_match_test.csv"), ("record",), "no_match_test.csv")
    c = collections.Counter(r["outcome"] for r in rs)
    print(f"  with the right trial taken away: {len(rs)} records; joined a trial {c['joined']}, wait {c['waits']}, start a trial of their own {c['new trial']}")

    c = collections.defaultdict(list)
    for r in once(rows(g / "hidden_trial_search.csv"), ("registry", "record"), "hidden_trial_search.csv"):
        c[r["registry"]].append(r["trial_found"] == r["trial_it_names"])
    print("  the search for duplicates, trial found again: " + ", ".join(f"{k} {sum(v)} of {len(v)}" for k, v in c.items()))


if __name__ == "__main__":
    check_crosswalks()
    statuses()
    types()
    linking()
    grouping()
