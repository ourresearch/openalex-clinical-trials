# Which papers report a trial's results

OpenAlex links clinical trials to papers, and says for each link whether the paper reports that trial's results. This page explains what we count as results, how we decide, and how often we are right. It is for anyone who wants to check our links, or make their own.

Two warnings first. If a trial has no results paper in OpenAlex, we haven't found one, and that doesn't mean there is none. And if it has one, its main results may still be unpublished: we count secondary analyses and conference abstracts too.

## The problem

The 2022 paper "[Lecanemab in Early Alzheimer's Disease](https://doi.org/10.1056/NEJMoa2212948)" prints the numbers of four trials. It reports the results of one, [Clarity AD](https://clinicaltrials.gov/study/NCT03887455). It only mentions the other three: [NCT01767311](https://clinicaltrials.gov/study/NCT01767311), [NCT04468659](https://clinicaltrials.gov/study/NCT04468659) and [NCT05269394](https://clinicaltrials.gov/study/NCT05269394). If you go by the numbers alone, all four trials get this paper as their results.

We found 2.3 million links between a paper and a trial. In about three of every four, we don't count the paper as the trial's results. It is a review, the trial's protocol, a paper about another trial, or something we aren't sure about.

The registries' own lists don't settle it. On ClinicalTrials.gov, whoever registers a trial can list papers as its results. (The registry also adds papers itself, from PubMed; we left those out here.) We compared the dates for 158,000 such listings. In 69% of them, the paper came out before the start date in the trial's record. [One trial](https://clinicaltrials.gov/study/NCT06798948), of a herbal mix for fatty liver, has a start date in March 2025 and lists four papers from 2022 to 2024.

## What we count as results

A paper reports a trial's results when it says what was measured in that trial's participants after they enrolled: outcomes, side effects, follow-up. The trial's own team may have written it, or somebody else. Describing the participants at the start doesn't count, and neither does quoting numbers from another paper.

| Reports results | Doesn't |
|---|---|
| The main results | The trial's protocol or analysis plan |
| A secondary, follow-up or subgroup analysis | A paper about who enrolled, or how they were recruited |
| An analysis that pools the participants' own data with other trials' | A review, or a meta-analysis of published numbers |
| A conference abstract with results | News, editorials and letters about results reported elsewhere |
| How many joined a feasibility trial, or how many cases a screening trial found, because that is what the trial set out to measure | Another trial's paper that quotes the results |

We didn't spell out the case of feasibility and screening trials to the models below, so we miss some of those papers. We don't tell main results from secondary ones. And when a trial has [several registrations](grouping-registrations.md), a paper that we find through any of them counts once, for the one trial.

**Why a paper about who enrolled doesn't count.** EMPA-REG OUTCOME tested empagliflozin in type 2 diabetes. A [2014 paper](https://doi.org/10.1055/s-0034-1374995) described the people who had joined. [The results](https://doi.org/10.1056/NEJMoa1504720) came out in 2015. Both use the participants' data, and you could count both. But people often come to these links to ask whether a trial's results are out, and in 2014 they weren't. An earlier version of our links had a looser rule. It gave about 5,100 trials a results paper where we now show none. For about half of them, that paper only says who enrolled, or is the trial's protocol. For the rest, the model wasn't sure enough.

**Why protocols have no label of their own.** The link answers one question: does this paper report this trial's results? OpenAlex marks most protocols [on the paper itself](https://help.openalex.org/data/study-designs/). If a protocol prints the numbers of two trials, we don't say which one it describes.

A trial's `cited_by_count` counts every paper linked to it, and `results_works` lists the ones that report its results.

## Other ways to do it

**Count every paper that prints the number.** That answers "who mentions this trial?" and not "what did this trial find?". We count those papers too, in `cited_by_count`.

**Go by the type of paper.** PubMed tags many papers as reports of trials. When a paper has that tag and prints one trial's number in its abstract, about nine in ten report that trial's results. When the number is only in the full text, it was 94 of the 114 we tested. That is a good start, but not enough.

**Search for papers that print no number.** People do this, and now models do: [TrialScout](https://doi.org/10.1016/j.jclinepi.2026.112484) searches PubMed by what is known about the trial, not only by its number. It can find papers that we miss. We link a paper only when there is something to point to: a trial number in the paper or in its PubMed or Crossref record, a citation of the registry's record, or the registry's own list.

## How we decide

**1. Find the pairs.** We look at a paper and a trial together when any of these holds:

- the paper prints the trial's number in its title, abstract or full text (we know the numbers of 26 registries);
- PubMed's or Crossref's record of the paper carries the number;
- the paper's reference list cites the registry's record of the trial;
- the registry lists the paper as the trial's output.

A number is ignored when the paper came out before the year in which the trial was registered. Papers that a registry lists only as background are kept apart, in the trial's `referenced_works`.

**2. Let rules settle the clear cases.** The answer is no when the paper:

- is a review, letter, editorial, correction, dataset or the like, unless PubMed also tags it as a report of a trial;
- prints one trial's number, and is tagged as a protocol or has a title that says so;
- only cites the registry's record in its reference list;
- came out before the trial started. Dates in records can be wrong, so when the number is only in the full text we ask the model instead.

**3. Have a model read the rest.** We use [Jev](https://typesafe.ai), a model from TypeSafe AI. It gets the trial's number, titles, sponsor, design and status, and the paper's title, abstract, journal, type and first authors. It is also told how long after the trial's start and end the paper came out. It picks one answer: the paper reports results, says only who enrolled, is the protocol, refers to the trial in another way, or has nothing to do with it; or it can't tell. Each answer gets a probability. We say yes when "reports results" gets at least 0.5.

When the paper prints the number only in its full text, the model also reads the text around it: 1,000 characters on each side, in up to three places. That helps it tell "this trial is registered as" from "as was seen in". Numbers deep in a paper often belong to another trial, so here a yes takes 0.8.

Some papers print the number of a trial whose registry we don't load yet. We keep the number, but the model knows nothing else about the trial. Nearly a quarter of our yeses are like this.

**4. Show only links that have been checked.** A new link waits until a rule has settled it or the model has read it. If the only evidence is the registry's list and the model says no, there is no link. When the facts we use about the paper or the trial change, the model reads the pair again, and the old answer stays until then. (A better copy of the paper's full text doesn't set that off yet. And if a paper prints two numbers of one trial, it can show a no for a night while the second number waits.) This runs every night, and the [code is public](https://github.com/ourresearch/openalex-walden/tree/main/notebooks/clinical_trials/links).

## How often it is right

A second model agreed with about 98 in 100 of our yeses. It called about 5 in 100 of our noes results after all, or 11 in 100 without the reviews and letters. No person read those samples.

People did search for the results of 2,253 trials in an earlier study. Of the journal papers they found, we count 64% as results of the right trial. For 74% of those trials we have at least one results paper, theirs or another.

### Against people's searches

For a [study of German university hospitals](https://doi.org/10.5281/zenodo.5141342), researchers searched by hand for each trial's results. When they found several papers, they kept the earliest. We took the study's 2,253 trials from ClinicalTrials.gov.

- **They found a journal paper for 1,520 trials.** We count 972 of those papers (64%) as results of the right trial. We link 58 more to the right trial, but don't count them as results.
- **We don't link the other 490.** 31 aren't in OpenAlex. For 221, the researchers didn't see the trial's number anywhere in the paper. For 214 they saw it only in the full text, and we have the full text of 11 of those. The last 24 they couldn't check.
- **For 1,127 of the 1,520 trials (74%) we have at least one results paper.** It can be a later paper, or a conference abstract.
- **They found nothing for 686 trials.** We have a results paper for 129 of those. For 88, the first one came out after the search had ended. Of the other 41, at least 18 have a conference abstract, which the study didn't count as a journal paper. Some are our mistakes.

(For the last 47 trials they found only an abstract or a thesis.)

### When we say yes

We grouped the yeses by how we found them. From each group we drew a random sample and had a second model, Claude Opus 5.5, judge it against [these instructions](../benchmarks/data/linking/definition.md). It didn't know our answer. Our target, set before: in each group, it must agree on at least 95% of the yeses it can decide. (That is the share we saw, not the low end of the range.) It couldn't decide about 1%.

In these tables, a pair is a trial number and a paper. A paper that prints two numbers of one trial makes two pairs, and is one link in OpenAlex. "Without the full text" means that the number is in the title, the abstract, or PubMed's or Crossref's record.

| How we found it | Yeses (pairs) | Judge agreed | Share (95% range) |
|---|---:|---:|---:|
| One number without the full text, tagged as a report of a trial | 204,000 | 184 of 186 | 98.9% (96.2–99.7) |
| One number without the full text, not tagged | 80,000 | 187 of 193 | 96.9% (93.4–98.6) |
| Several numbers without the full text | 57,000 | 284 of 297 | 95.6% (92.7–97.4) |
| No number without the full text, but the registry lists the paper | 27,000 | 380 of 395 | 96.2% (93.8–97.7) |
| A number only in the full text | 202,000 | 412 of 420 | 98.1% (96.3–99.0) |

The tags are PubMed's publication types and OpenAlex's own [study designs](https://help.openalex.org/data/study-designs/). In the first two rows we raised the threshold after the draw, and counted the part of the sample that was still a yes. The 420 pairs in the last row are for trials whose records we hold. In a separate sample for registries that we don't load, the judge agreed on 107 of 110.

Neither model read the whole paper. Both saw its title and abstract. When the number was only in the full text, they also saw the passages around it, and the judge saw twice as much. For registries that we don't load, neither knew anything about the trial, so neither could notice a wrong number. So they can make the same mistake. A third model, GPT-6 Astra, read 160 yeses from an earlier sample of the first four groups. It agreed on 138, disagreed on none and couldn't decide 22.

### When we say no

The judge read about 2,700 noes, more of the doubtful ones. We weighted them back to their share of all noes.

| Why we say no | Noes (pairs) | Judge called them results |
|---|---:|---:|
| A review, letter or the like | 1,063,000 | 1% |
| A protocol, or older than the trial | 41,000 | under 1% |
| Number without the full text, and the model says no | 91,000 | 28% |
| Number only in the full text, and the model says no | 470,000 | 6% |
| The same, for a registry that we don't load | 34,000 | 35% |
| The registry lists the paper, or the paper only cites the registry's record | 3,000 | 19% |
| All | 1,703,000 | 5% |

So a no means that we didn't find enough to say yes. Of all the results papers among the pairs we looked at, we say yes to about 87%. Papers that we never paired with their trial aren't in that number.

### How we set the thresholds

For numbers found only in the full text, we first gave the model 120 characters on each side and asked for a probability of 0.5. The judge agreed on 371 of 398 yeses (93.2%). With 1,000 characters and 0.8, it agreed on 412 of 420 in a new sample.

For papers with several numbers, we first took the model's answer without a minimum. The judge agreed on 183 of 194 (94.3%). With a minimum of 0.5, it agreed on 284 of 297 in a new sample. Papers with one number had passed without a minimum. But when we drew only from their yeses under 0.5, the judge agreed on about half of the tagged ones and 78% of the others. So they need 0.5 now too.

The price is missed results. Of the papers with a number only in the full text that get between 0.3 and 0.8, about half do report results. We tried seven other models on those, alone and in pairs, and none reached our target on a new sample.

### Reading the numbers

We tested 203 combinations of a registry's number and a place in the paper, and use the 194 where at least 98% of the numbers we checked were right. When PubMed has a ClinicalTrials.gov number for a paper and we have the full text, we find the number there 94% of the time.

The samples, the verdicts and the comparison with people are in [benchmarks/data/linking](../benchmarks/data/linking). `python3 benchmarks/score.py` counts the main numbers again, and the [notes](../benchmarks/README.md) say what it can't.

## When we get it wrong

Known weak spots:

- **Papers that print no number, and full texts we don't have.** If the number isn't in the title, the abstract, the PubMed or Crossref record or a full text that we hold, and no registry lists the paper, we miss it. We hold more full texts of open access papers, so be careful when you compare those with others.
- **Results that are only in the registry.** Many trials post a table of results there and publish no paper. That is another field, `results_posted_date`.
- **Wrong numbers in print.** A [2012 trial of an ambulance for stroke patients](https://doi.org/10.1016/S1474-4422(12)70057-1) prints the number of [another stroke trial](https://clinicaltrials.gov/study/NCT00153036), and we list it as that trial's results.
- **Abstracts that announce a new trial.** They often quote an earlier trial's results and print its number. [This one](https://doi.org/10.1200/JCO.2020.38.15_suppl.TPS7565) does, and we wrongly list it as the earlier trial's results.
- **Sister trials.** A registry sometimes lists a paper about another trial of the same drug, and from a title and an abstract that can be hard to see.
- **Registries we don't load yet.** The model knows only the trial's number. When that number is only in the full text, about a third of our noes are wrong.

If you find a link that is wrong or missing, open an issue in this repository with the trial's number and the paper's DOI.
