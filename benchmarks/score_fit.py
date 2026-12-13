#!/usr/bin/env python3
"""Score how well each standard list of trial statuses fits registries' own words. Standard library only.

    cd benchmarks; python3 score_fit.py ../crosswalks/trial-statuses.csv data/trial-statuses/standards.csv [--strict]

CROSSWALK_CSV has one row per registry word, with trial_states (the situations a trial can be in when the registry uses the word;
states.csv says what each code means) and records (how many of the registry's records have it). STANDARDS_CSV has the same sets for
each standard's values.

A list can represent a word if all of the word's situations fall inside one of the list's values. It keeps the meaning if that value
covers the same situations and no others. Recruiting by invitation (I) is forgiven on both sides wherever a word or value also covers
ordinary recruiting (O0, O1); --strict forgives nothing.

Left out: words with no count; words that say nothing of the trial (no trial_states); ClinicalTrials.gov itself; two portals that show
other registries' records; and Brazil's registry, which publishes a count for one of its words only. The WHO's "Other" and FHIR's "overall-study" say nothing of a trial's progress, so STANDARDS_CSV leaves them out."""
import csv, sys

OUT = {"clinicaltrials_gov", "ictrp", "health_canada_portal", "rebec"}

def main(crosswalk, standards, strict):
    def key(states):
        return states - {"I"} if not strict and states & {"O0", "O1"} else states
    lists = {}
    for r in csv.DictReader(open(standards, encoding="utf-8")):
        lists.setdefault(r["standard"], []).append(set(r["trial_states"].split()))
    words = [(r["registry"], r["loaded_first"] == "yes", key(set(r["trial_states"].split())), int(r["records"]))
             for r in csv.DictReader(open(crosswalk, encoding="utf-8")) if r["trial_states"] and r["records"] and r["registry"] not in OUT]
    for title, rows in (("Registries loaded first", [w for w in words if w[1]]), ("Every registry with counts", words)):
        total = sum(w[3] for w in rows)
        print(f"{title}: {len({w[0] for w in rows})} registries, {total:,} records")
        for name, values in lists.items():
            says = sum(n for _, _, s, n in rows if any(s <= v for v in values))
            keeps = sum(n for _, _, s, n in rows if any(s == key(v) for v in values))
            print(f"  {name:40} can represent {says / total:6.1%}   keeps the meaning {keeps / total:6.1%}")

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--strict"]
    if len(args) != 2: sys.exit(__doc__)
    main(*args, "--strict" in sys.argv)
