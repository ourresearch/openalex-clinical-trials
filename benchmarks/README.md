# Benchmarks

The evidence behind the numbers in [docs/](../docs). `python3 benchmarks/score.py` recounts them from the files below. It needs only Python's standard library.

## data/trial-statuses

Explained in [trial statuses](../docs/trial-statuses.md).

| File | What it holds |
|---|---|
| `fit.csv` | For each registry and each candidate list: how many of the registry's words, and of its records, the list can say, and how many keep their meaning |
| `adoption.csv` | For each registry: how many of each list's values it has |
| `agreement.csv` | Trials in both ISRCTN and ClinicalTrials.gov: ISRCTN's status, and what ClinicalTrials.gov says |

## data/intervention-types

| File | What it holds |
|---|---|
| `isrctn-vs-ctgov-same-trial.tsv` | Trials in both registries: ISRCTN's one type for the trial, the types ClinicalTrials.gov gives its treatments (joined with `+`), and how many trials have that pair |

## data/grouping

Explained in [when two registrations are one trial](../docs/grouping-registrations.md). Records are named `registry:number`: `nct` is ClinicalTrials.gov, `humres` Switzerland, `renis` Argentina, `eclaire` France, `drks` Germany, `healthcanada` Canada and `tfda` Taiwan. Verdicts are model outputs: the reviewer is Claude Opus 5.5 and the second reader GPT-6 Astra.

| File | What it holds |
|---|---|
| `hand_check_isrctn.csv` | 200 joins between ISRCTN and ClinicalTrials.gov that we read by hand: sample 1 under the first rule, sample 2 under the stricter one |
| `reviewer_known_answers.csv` | The reviewer on pairs whose answer we knew |
| `shared_code_joins.csv` | The reviewer on joins made by protocol code and title |
| `screen.csv` | The small model that reads near titles first, beside the reviewer's verdict on the same pairs |
| `second_reader.csv` | The second reader on pairs the reviewer called the same with medium confidence, and on controls. `drawn_as` says which: rows starting with `gate` have a known answer |
| `blind_test.csv` | 341 records with their printed number hidden: the trial they print, the trial they joined, and the outcome |
| `hidden_trial_search.csv` | The search for duplicates, on records whose trial we knew |

The known answers come from the numbers registrants print, and those are sometimes a related study's. Where a verdict and the printed number disagreed in the blind test, we read both records.
