# When two registrations are one trial

OpenAlex keeps one record for each clinical trial, with every registry's record of it inside. This page explains why, how we decide that two registrations are the same trial, and how often we get it right. It is for anyone who wants to check our grouping, or do their own.

## The problem

RECOVERY, the British trial that showed a cheap steroid cuts deaths from COVID-19, is registered as [ISRCTN50189673](https://www.isrctn.com/ISRCTN50189673) in Britain and as [NCT04381936](https://clinicaltrials.gov/study/NCT04381936) in the United States. It is one trial. Somebody who counts registrations counts it twice, and a paper that prints only one of the numbers seems to have nothing to do with the other record.

Many large trials are like this, because a registry, a journal, a funder or a national law asked for a record of its own. Each registry writes its record separately: in its own language, with its own dates, and often for its own country's part of the trial only. Sometimes a record prints the other registry's number. Often it doesn't.

Two other things look like the same trial and aren't. Drug companies run sister trials whose titles differ by one word. And registrants print the numbers of related studies: an earlier pilot, the parent trial, a follow-up.

## What we count as one trial

One study, with one protocol and one set of participants, registered more than once. A national registry's record of its own country's part is the same trial. These are different trials:

- another phase, another dose question or another group of patients in the same drug's program;
- a pilot, an extension or a follow-up study with a registration of its own;
- a sub-study registered separately, such as a process evaluation;
- the same question asked in parallel by two teams.

When we can't tell, we keep the two apart. Putting two trials into one record mixes their papers and their funding, and that is harder to notice than a duplicate.

## Other ways to do it

**One record for each registration, linked together.** The World Health Organization's [search portal](https://www.who.int/tools/clinical-trials-registry-platform/the-ictrp-search-portal/linking-related-records-on-the-ictrp-search-portal) works this way. It keeps each registry's record and shows related ones together, by matching the main number of one record to the secondary numbers printed in another. That needs no judgment. But a printed number can belong to a related study, and two records that print no number never meet.

We chose one record for the whole trial because people ask about trials: how many a funder paid for, or which papers came out of one. Each registry's version stays inside, with its own number, title, dates and status.

**A universal number.** The WHO also offers a [Universal Trial Number](https://www.who.int/tools/clinical-trials-registry-platform/unambiguous-trial-identification/the-universal-trial-number-(utn)), to be requested early and printed on every registration. If every record printed one, this page wouldn't be needed. Fewer than 1 in 100 records on ClinicalTrials.gov do (about 4,300 of 616,000 in December 2026).

## How we decide

**1. Find pairs worth comparing.** Two records from different registries are compared when any of these holds:

- one prints the other's number;
- both print the same EU trial number;
- both print the same sponsor's protocol code, and the sponsor or most of the title agrees;
- their titles mean nearly the same thing, in any language. A small model, Claude Haiku 5.5, first writes the two English titles ClinicalTrials.gov would give each national record: one for the public and one with the design, the treatment and the condition. We turn every title into a vector with [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B). Each of a record's titles, its own and the two English ones, gets a list from each other registry: up to eight records with the nearest titles, within 0.06 of the best one. Each must reach a cosine similarity of 0.80 on ClinicalTrials.gov, 0.85 on ISRCTN and 0.75 elsewhere.

**2. Join the plain cases by rule.** The rule needs two things: a shared number, and records that agree.

| What they share | Also needed |
|---|---|
| Each prints the other's number | The same acronym, the same sponsor, or 30% of the title's words |
| One prints the other's number, or both print one EU number | The same acronym, with 20% of the title's words or nearly the same sponsor name; or 60% of the title's words; or 40% and the same sponsor |
| The same protocol code | 60% of the title's words, and no difference in phase |

"30% of the title's words" means that the words found in both titles are 30% of all the different words in the two. Each record may have a public title and a scientific one, and the closest pair counts. A German or Chinese title shares few words with an English one, so most such pairs go on to the next step. Common words such as "study" and "randomized", and words of one or two letters, don't count. "The same sponsor" means that a sponsor or collaborator named in one record shares at least half the words of its name with one in the other, counted the same way.

The second row is stricter because a number printed on one side only is often a related study's. A pair is not joined by rule if either record is tied as strongly to a second record of the other registry, or if only one of the two calls itself a sub-study.

**3. Have a model read the rest.** Claude Opus 5.5 gets both records side by side (titles, sponsors, protocol codes, design, conditions, treatments, countries, dates, size and printed numbers) and our definition of one trial. It answers same, different or unsure, with its confidence. Only "same" with high confidence joins two records. Pairs that have nothing in common but a near title go through a small model first, Claude Haiku 5.5, which drops the plainly different ones.

**4. Ask a second model when the first is fairly sure.** GPT-6 Astra, from another company, reads the pairs that Opus called the same with medium confidence. They join only if it says "same" with high confidence. (Pairs between ISRCTN and ClinicalTrials.gov don't get this second reading. There, medium confidence isn't enough.)

When a pair rests on titles alone, a model must also have read and rejected every sister trial whose title is as near.

**5. Check the whole group.** The strongest evidence joins first: printed numbers, then codes, then titles. A trial holds at most five registrations and at most one from each registry. The limit of five stops one wrong link from chaining many trials together. It is a safeguard for now: few trials reach it with eight registries, and we expect to raise it as we add more. Two records that were judged different never end up in one trial through a third. And a third registry's record can't be the only thing that links a ClinicalTrials.gov trial to an ISRCTN one, because those two are matched with each other first, by a rule we checked by hand.

**6. Take one more look before a record starts a trial.** The lists in step 1 are short, so a record whose title has many neighbours can miss its own trial. So a national record that would start a trial of its own gets one longer list first: its 12 nearest titles on ClinicalTrials.gov and ISRCTN, its 20 nearest among the ClinicalTrials.gov trials with a site in the record's own country, and up to 8 records that share a number or an acronym with it. The small model names up to three that could be the same study, and those are read like any other pair, in steps 3 to 5. This look can only add pairs to read. It never joins two records by itself.

**7. If it is still open, wait.** A new record that may belong to a trial we already have is left out of OpenAlex until that is settled, and so is one that prints another registry's number without being joined to it. A trial that is missing is easier to fix than one that is there twice. But a wait can be long: the models read a pair again only when one of the two records changes.

No rule joins two records on their titles alone: a model always reads both first. All of this runs every night on new and changed records, and the [code is public](https://github.com/ourresearch/openalex-walden/tree/main/notebooks/clinical_trials/sources/registry_pairs).

## How often it is right

In short: we found very few wrong joins. What we miss more often is a join that should be there.

These tests check one join at a time, nearly always with a ClinicalTrials.gov record. We haven't checked a sample of whole trials with three or more registrations. And most of them lean on the numbers that registrants print, which are sometimes a related study's. Where our answer and the printed number disagreed, we read both records. Where they agreed, we mostly didn't, so a mistake that both make would go unseen.

**Joins by printed number.** We read 100 pairs that our first rule had joined between ISRCTN and ClinicalTrials.gov, and 95 were right. The five wrong ones had all printed a related study's number. One was a British trial of exercise for people with chronic kidney disease ([ISRCTN36489137](https://www.isrctn.com/ISRCTN36489137)) that prints the number of a study of [handgrip exercise before dialysis](https://clinicaltrials.gov/study/NCT01061008). We made the rule stricter, drew 100 new pairs, and all 100 were right.

**Joins by protocol code.** For some pairs of a British record and a ClinicalTrials.gov one that share a protocol code and most of the title, one of the two also prints a number from the other registry, so we could check the code against it. They agreed for 419 of 426. We read the other seven. In five the join is right, because the trial is registered twice or the printed number is a mistake. In two it is wrong, because the code is an earlier trial's: the Canadian trial [ISRCTN12367952](https://www.isrctn.com/ISRCTN12367952) prints the code of [its pilot](https://clinicaltrials.gov/study/NCT06878443). The first model also read 260 such joins from Canada and Taiwan. It called all of them the same trial, 257 with high confidence and 3 with medium. That shows that the model and the rule agree, not that both are right.

**The models on pairs with a known answer.** Most of the pairs that are the same trial print each other's number and agree on a second fact, such as the sponsor's code in the title. The different ones are hard on purpose: a record beside its trial's closest sister, from the same sponsor and with the most similar title. We removed the number that gives the answer away, or put the sister's in. The table counts the pairs that the first model called the same with high confidence.

| Pairs | The same trial | Different trials |
|---|---:|---:|
| ISRCTN and ClinicalTrials.gov | 40 of 40 | 0 of 50 |
| Other registries, many in two languages | 74 of 85 | 0 of 81 |

It called 10 of the other 11 the same with medium confidence. We added the second model after seeing that, and it joined 9 of the 10. None of the different pairs reached it here, so this test doesn't show how often it would join one wrongly. When we gave it every pair, it was sure of 82 of the 85, and wrongly sure of 1 of the 81.

The small model that reads near titles first kept all 186 pairs that the first model was sure of, and dropped 260 of 285 near titles drawn at random. Neither saw the printed numbers.

**A record with its number hidden.** Can we find a record's trial without its number? We took 343 that print a ClinicalTrials.gov number, most of them Swiss or Argentine and some French, so mostly in German, Spanish or French. We drew 200 at random, and chose the other 143 because a sister trial looks much like theirs. We removed the number from both records and ran steps 1 to 5 and 7 above, looking for pairs by title only. Step 6, the one more look, runs only in the nightly build, so this test leaves it out.

| What happened | Drawn at random | Chosen for a look-alike |
|---|---:|---:|
| Joined the trial whose number it prints | 147 | 111 |
| Joined another trial | 2 | 6 |
| Left to wait | 45 | 24 |
| Started a trial of its own | 6 | 2 |

We read the eight that joined another trial, and in each the join is right and the printed number is a related study's. One is a [Swiss record](https://www.humanforschung-schweiz.ch/en/trial-search/study-detail/44869) titled LEAP-003, a trial of two cancer drugs. It prints the number of [LEAP-004](https://clinicaltrials.gov/study/NCT03776136). We joined it to [LEAP-003](https://clinicaltrials.gov/study/NCT03820986). We didn't read the 258 that joined the trial they print.

So none of the 266 joins is known to be wrong. But nearly all of these records have a right trial to find, and a record that has none might be tempted by a look-alike. So we ran the test again with the right trial taken off the list: the one the record prints, or in eight cases the one we had found to be right. We left out one record whose right trial we couldn't tell, so this test has 342. Of them, 317 still had a similar title to choose from. None of the 342 joined any trial: 150 were left to wait, and the other 192 started a trial of their own, which is then the right answer. The price shows here too: even with no right trial to find, nearly half were held back.

The misses are in the last row of the table above. We read all eight of those records, and each has its trial on ClinicalTrials.gov already, so each would become a second copy of it. In every case the title search never listed the right trial. Often the two titles say it differently: the [Swiss record of FREEBASE](https://www.humanforschung-schweiz.ch/en/trial-search/study-detail/52544) calls it "a new, holistic exercise programme for patients after obesity surgery", and [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT04413812) calls it "Fostering Exercise After Bariatric Surgery". Step 6 was added after this test to catch records like these.

This doesn't tell us how many of the records that really print no number will be duplicates. All of these print one, so they have a ClinicalTrials.gov record to find. Many of the others may have none.

**Looking harder for duplicates.** To find that out, before we add a registry, we take a sample of the records that would become new trials and search for each one with more effort. A model writes the searches, in English, for ClinicalTrials.gov's own search and for ISRCTN, and reads what comes back. That estimates how often a record we would make a new trial already has one on ClinicalTrials.gov or ISRCTN. The search can miss a match, and it doesn't look in the other national registries. To know whether the search can be trusted, we first ran it on records whose trial we knew, with the number hidden:

| Registry | Its trial was found |
|---|---:|
| Switzerland (HumRes) | 60 of 60 |
| Canada (Health Canada) | 38 of 38 |
| Germany (DRKS) | 27 of 28 |
| France (ECLAIRE) | 59 of 60 |
| Argentina (RENIS) | 58 of 60 |

Taiwan isn't in this table: we had no such records to test on, so its result below rests on a search we couldn't check there.

Then, for each registry, we drew 100 records that the process above would have made new trials (Germany 119, over two draws), and searched for each. A registry is added only if the model finds the trial already on ClinicalTrials.gov or ISRCTN for at most 2 of them. We count every match it finds, however unsure. Argentina had only 85 such records, so we searched them all and held it to the same 2.

| Registry | Records searched | Matches found |
|---|---:|---:|
| Germany (DRKS) | 119 | 0 |
| Switzerland (HumRes) | 100 | 2 |
| France (ECLAIRE) | 100 | 2 |
| Canada (Health Canada) | 100 | 1 |
| Taiwan (TFDA) | 100 | 0 |
| Argentina (RENIS) | 85, all it had | 2 |

All six passed. One of France's two shows what still slips through: TOPGUN, a trial of a sirolimus gel for lymphatic malformations of the tongue, has the same title in English on both registries ([ECLAIRE 2024-515955-39-01](https://eclaire-api.sante.gouv.fr/R4/ResearchStudy/2024-515955-39-01) and [NCT04128722](https://clinicaltrials.gov/study/NCT04128722)), and we are still finding out why the one more look missed it.

The pairs and verdicts behind these numbers are in [benchmarks/data/grouping](../benchmarks/data/grouping), with a line on each record we read by hand. `python3 benchmarks/score.py` counts them again.

## Which registration speaks for the trial

A trial's record shows one registration's title, status, dates and size, and never a mix of two. ClinicalTrials.gov's comes first when there is one, because its records are the most detailed and papers cite its numbers most. Next comes the earliest registration in a registry that describes whole trials, such as ISRCTN or Germany's. A notice that describes only one country's part leads only when nothing else registers the trial, and then the earliest one does. Its status still isn't the whole trial's, so it stays on the registration, and the trial's own status is empty ([why](trial-statuses.md#how-other-registries-words-fit)).

## When we get it wrong

A grouping is our judgment, so a trial has an OpenAlex ID of its own, such as [R1000193825](https://api.openalex.org/clinical-trials/R1000193825) for RECOVERY. If two trials turn out to be one, the newer ID redirects to the older. If a registration was joined by mistake, it leaves with the ID it had before, or a new one. An ID is never given to another trial.

Known weak spots:

- **Duplicates.** A national record that prints no number and has a short title, or one written for the public, can become a second copy of a trial.
- **Trials that wait.** A record that can't be told from its sister trials is left out, and may stay out. So a count of one country's trials can come out low.
- **Twins in one registry.** Two records of one trial inside the same registry stay two trials, even when they are the same study.
- **Registrations we don't hold.** A trial can print the number of a registry we don't load. We keep the number and make no record from it.

If you find two records that should be one trial, or one that should be two, open an issue in this repository with the registry numbers.
