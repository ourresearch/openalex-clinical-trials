# Benchmarks

The evidence behind the numbers in [docs/](../docs). `python3 benchmarks/score.py` recounts them from the files below. It needs only Python's standard library.

## data/trial-statuses

Explained in [trial statuses](../docs/trial-statuses.md).

| File | What it holds |
|---|---|
| `states.csv` | The 18 situations a trial can be in, with the codes the other files use |
| `standards.csv` | Each standard's values, as sets of those situations, and how each compares with our list |
| `fit.csv` | For each registry and each candidate list: how many of the registry's words, and of its records, the list can represent, and how many keep their meaning |
| `adoption.csv` | For each registry: how many of each list's values it has |
| `agreement.csv` | Trials in both ISRCTN and ClinicalTrials.gov: ISRCTN's status, and what ClinicalTrials.gov says |

[score_fit.py](score_fit.py) works out how well each list fits, from the crosswalk and `standards.csv`. `score.py` runs it four times: with and without the exception for recruiting by invitation, and with and without the British statuses that are worked out from dates.

## data/intervention-types

Explained in [treatment types](../docs/intervention-types.md).

| File | What it holds |
|---|---|
| `isrctn-vs-ctgov-same-trial.tsv` | Trials in both registries: ISRCTN's one type for the trial, the types ClinicalTrials.gov gives its treatments (joined with `+`), and how many trials have that pair |
| `ctgov-type-sets.tsv` | Every set of types that an interventional trial on ClinicalTrials.gov states, and how many trials state it |
| `ctgov-to-ich-m11.tsv` | How we matched each of those types with ICH M11's list |

## data/linking

Explained in [which papers report a trial's results](../docs/linking-papers.md). Each pair is a trial's number and a paper's OpenAlex ID, so `W2119589894` is at `https://api.openalex.org/works/W2119589894`. The model is Jev 1.13 and the judge Claude Opus 5.5.

| File | What it holds |
|---|---|
| `definition.md` | What the judge was told, word for word |
| `verdicts.csv` | 4,137 pairs of a trial and a paper: how the paper names the trial (`found_by`), our answer (`reports_results`), the model's answer and the probability it gave to "reports results", and the judge's verdict |
| `groups.csv` | All the pairs we looked at, grouped by kind, the model's answer and its probability: how many there are, whether we link them, our answer, how many the judge decided, how many of those report results, and the estimate for the whole group |
| `hand_search.csv` | 2,253 trials of German university hospitals for which people searched for the results: whether they found a paper, what we say about that paper, how many results papers we have, when the people stopped searching, and when our first results paper came out |

To measure how often a yes is right, use only the rows of `verdicts.csv` with `drawn` = `random` and `after_the_rule_was_fixed` = `yes`. The others were drawn by the model's answer, so the doubtful ones are over-represented, or had a part in setting a rule. The judge's verdict can be `can't tell`. We leave those out, and we count them.

In `groups.csv`, a group with no judged pairs of its own takes the rate of its kind. It counts every verdict we have, some of them from earlier tests that aren't in `verdicts.csv`, so its numbers for a yes differ a little from the random samples'.

The trials and people's findings in `hand_search.csv` are from the [IntoValue dataset](https://doi.org/10.5281/zenodo.5141342) by Nico Riedel and others (CC BY 4.0), in its [updated version](https://github.com/maia-sh/intovalue-data). We kept the trials that fit the study's criteria, as its authors do, and left out those from the German registry.

## data/grouping

Explained in [when two registrations are one trial](../docs/grouping-registrations.md). Records are named `registry:number`: `nct` is ClinicalTrials.gov, `humres` Switzerland, `renis` Argentina, `eclaire` France, `drks` Germany, `healthcanada` Canada and `tfda` Taiwan. The verdicts are the models' own. The reviewer is Claude Opus 5.5, the second reader GPT-6 Astra and the screen Claude Haiku 5.5.

| File | What it holds |
|---|---|
| `hand_check_isrctn.csv` | 200 joins between ISRCTN and ClinicalTrials.gov that we read by hand: sample 1 under the first rule, sample 2 under the stricter one |
| `shared_code_vs_printed.csv` | 426 British records joined by protocol code and title that also print a number, and whether the two agree |
| `shared_code_joins.csv` | The reviewer on joins made by protocol code and title |
| `reviewer_known_answers.csv` | The reviewer on pairs with a known answer: records that print each other's number, most of them agreeing on a second fact too, and records beside their trial's closest sister |
| `second_reader.csv` | The second reader on pairs the reviewer called the same with medium confidence, and on controls. `drawn_as` says which: `known same` and `known different` have a known answer |
| `screen.csv` | The small model that reads near titles first, beside the reviewer's verdict on the same pairs |
| `blind_test.csv` | 343 records with their printed number hidden: how many near titles the search found, whether the printed trial was one of them, the trial the record joined, and the outcome |
| `no_match_test.csv` | The same test with the record's right trial taken away (342 records: one whose right trial is unclear is left out). `near_titles` is 0 where nothing else was near |
| `read_by_hand.csv` | Every record of these tests that we read ourselves because it joined another trial than the one it prints, or none: the right trial, and why |
| `hidden_trial_search.csv` | The search for duplicates, on records whose trial we knew |
| `duplicate_checks.csv` | Each registry's duplicate check before it was added: records that would have started a trial of their own, and the trial the search found already held, if any, with the model's confidence |

The known answers come from the numbers registrants print, and those are sometimes a related study's. Where a join and the printed number disagreed, we read both records. Where they agreed, we didn't.

## What you can't recount from here

- **Counts of registries' records**, such as ClinicalTrials.gov's 615,845. They are from the registries' own sites or our copies of their public records, in December 2026. The crosswalk has the count for each word.
- **Small samples we read by hand**, where the document gives only the result: 106 French trials, 100 treatments typed Other and 47 typed Genetic.
- **How well we read trial numbers in papers** (7,500 numbers and the text around them), and how many links there are in all. The papers' text isn't ours to publish.
- **The second judge on links to papers**, 160 pairs, and the seven models we tried on doubtful ones. The document gives the results.
- **Which papers print the trial's number**, in the comparison with people's searches. That is in the updated IntoValue dataset.
- **The models' answers.** You can ask the same question again, but a model may answer differently, and a later version surely will.
