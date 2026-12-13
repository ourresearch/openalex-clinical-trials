#!/usr/bin/env python3
"""Recompute the numbers in docs/ from the files in this repository. Standard library only, about a second.

usage: python3 benchmarks/score.py"""
import collections
import csv
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DATA, CROSS = HERE / "data", HERE.parent / "crosswalks"


def rows(path, delimiter=","):
    with open(path, newline="") as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def pct(a, b):
    return f"{a:,} of {b:,} ({100 * a / b:.1f}%)" if b else "none"


def check_crosswalks():
    """Every word must lead to a value on our list, and the CSV must say what the JSON says."""
    for name, field, key in (("trial-statuses", "status", "registry"), ("intervention-types", "type", "list")):
        d = json.loads((CROSS / f"{name}.json").read_text())
        ids = {v["id"].rsplit("/", 1)[1] for v in d["values"]}
        words = {(slug if key == "registry" else r["name"], w, m[field] or "") for slug, r in d["registries"].items() for w, m in r["words"].items()}
        used = {x for _, _, x in words if x}
        assert used <= ids, f"{name}: not on the list: {used - ids}"
        table = {(r[key], r["their_word"], r[field]) for r in rows(CROSS / f"{name}.csv") if r.get("kind") != "standard" and (r["match"] or r["their_word"])}
        assert table == {x for x in words if x[1]} | {x for x in words if not x[1] and x in table}, f"{name}: the CSV and the JSON differ"
        with_words = sum(1 for r in d["registries"].values() if r["words"])
        print(f"{name}: {len(ids)} values; {len(words)} words from {with_words} registries, {sum(1 for w in words if w[2])} of them lead to one value")


def statuses():
    print("\nTrial statuses")
    d = json.loads((CROSS / "trial-statuses.json").read_text())
    ct = {w: m["records"] for w, m in d["registries"]["clinicaltrials_gov"]["words"].items() if m["status"]}
    total = sum(ct.values())
    print(f"  ClinicalTrials.gov trials with a current status: {total:,}")
    for w, n in ct.items():
        print(f"    {w:26} {100 * n / total:5.1f}%")
    fit = rows(DATA / "trial-statuses/fit.csv")
    num = lambda r, k: int(float(r[k] or 0))  # noqa: E731
    for label, keep in (("the seven other registries loaded first", lambda r: r["launch"] == "yes" and r["registry"] != "clinicaltrials_gov"),
                        ("every registry with counts, ClinicalTrials.gov left out", lambda r: r["registry"] != "clinicaltrials_gov")):
        print(f"  {label}:")
        by = collections.defaultdict(lambda: [0, 0, 0])
        for r in filter(keep, fit):
            for i, k in enumerate(("trials_with_such_a_word", "trials_it_can_say", "trials_same_meaning")):
                by[r["list"]][i] += num(r, k)
        for name, (n, say, same) in by.items():
            print(f"    {name:24} {n:9,} records   can say the word {100 * say / n:5.1f}%   keeps its meaning {100 * same / n:5.1f}%")
    for r in rows(DATA / "trial-statuses/agreement.csv"):
        n = int(r["trials_also_at_clinicaltrials_gov"]) - int(r["unknown"])
        if r["raw_value"] == "Completed":
            print(f"  ISRCTN says Completed, ClinicalTrials.gov agrees: {pct(int(r['completed']), n)}")


def types():
    print("\nTreatment types")
    same = {"Drug": "DRUG", "Device": "DEVICE", "Behavioural": "BEHAVIORAL", "Procedure/Surgery": "PROCEDURE", "Biological/Vaccine": "BIOLOGICAL",
            "Supplement": "DIETARY_SUPPLEMENT", "Genetic": "GENETIC"}
    n, hit, every = collections.Counter(), collections.Counter(), 0
    for r in rows(DATA / "intervention-types/isrctn-vs-ctgov-same-trial.tsv", "\t"):
        every += int(r["n"])
        if r["isrctn_type"] in same:
            n[r["isrctn_type"]] += int(r["n"])
            hit[r["isrctn_type"]] += int(r["n"]) if same[r["isrctn_type"]] in r["ct"].split("+") else 0
    print(f"  trials in both ISRCTN and ClinicalTrials.gov: {every:,}")
    print(f"  ISRCTN names a kind and ClinicalTrials.gov lists a treatment of it: {pct(sum(hit.values()), sum(n.values()))}")
    for k in same:
        print(f"    {k:20} {pct(hit[k], n[k])}")


def grouping():
    print("\nGrouping registrations into trials")
    g = DATA / "grouping"
    by = collections.Counter((r["sample"], r["same_trial"]) for r in rows(g / "hand_check_isrctn.csv"))
    print(f"  ISRCTN joins read by hand: first rule {by['1', 'yes']} of 100 right, tightened rule {by['2', 'yes']} of 100")
    for rubric in ("ISRCTN with ClinicalTrials.gov", "any two registries"):
        rs = [r for r in rows(g / "reviewer_known_answers.csv") if r["rubric"] == rubric]
        c = collections.Counter((r["known_answer"], r["verdict"] if r["verdict"] != "same" else f"same, {r['confidence']}") for r in rs)
        print(f"  reviewer on known answers, {rubric}:")
        for (truth, verdict), k in sorted(c.items()):
            print(f"    really {truth:10} called {verdict:13} {k}")
    c = collections.Counter(r["reviewer_verdict"] for r in rows(g / "shared_code_joins.csv"))
    print(f"  joins on a shared sponsor code, read by the reviewer: {c['same']} of {sum(c.values())} the same trial")
    rs = rows(g / "screen.csv")
    sure = [r for r in rs if (r["reviewer_verdict"], r["confidence"]) == ("same", "high")]
    near = [r for r in rs if r["drawn_as"] == "near title"]
    print(f"  screen: keeps {sum(r['screen_lets_through'] == 'yes' for r in sure)} of {len(sure)} sure matches, "
          f"drops {sum(r['screen_lets_through'] == 'no' for r in near)} of {len(near)} random near titles")
    rs = rows(g / "second_reader.csv")
    for k, label in (("gate, same", "really the same"), ("gate, different", "really different")):
        s = [r for r in rs if r["drawn_as"] == k]
        print(f"  second reader, pairs {label}: called the same with high confidence "
              f"{sum((r['second_reader_verdict'], r['confidence']) == ('same', 'high') for r in s)} of {len(s)}")
    rs = rows(g / "blind_test.csv")
    joined = [r for r in rs if r["joined_trial"]]
    c = collections.Counter(r["outcome"] for r in rs)
    print(f"  blind test: {len(rs)} records ({sum(r['drawn_as'] == 'twins' for r in rs)} with look-alike trials); {len(joined)} joined a trial, "
          f"{sum(r['joined_trial'] == r['printed_trial'] for r in joined)} of them the one they print; {c['waits']} wait; {c['new trial']} start a trial of their own")
    for r in joined:
        if r["joined_trial"] != r["printed_trial"]:
            print(f"    {r['record']} joined {r['joined_trial']}, prints {r['printed_trial']}")
    c = collections.defaultdict(list)
    for r in rows(g / "hidden_trial_search.csv"):
        c[r["registry"]].append(r["trial_found"] == r["trial_it_names"])
    print("  a trial hidden from the search, found again: " + ", ".join(f"{k} {sum(v)} of {len(v)}" for k, v in c.items()))


if __name__ == "__main__":
    check_crosswalks()
    statuses()
    types()
    grouping()
