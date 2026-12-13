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
- their titles mean nearly the same thing, in any language. We turn each title into a vector with [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) and compare a record with the ones whose titles are nearest.

**2. Join the plain cases by rule.** The rule needs two things: a shared number, and records that agree.

| What they share | Also needed |
|---|---|
| Each prints the other's number | The same acronym, the same sponsor, or 30% of the title's words |
| One prints the other's number, or both print one EU number | The same acronym and a similar title or sponsor; or 60% of the title's words; or 40% and the same sponsor |
| The same protocol code | 60% of the title's words, and no difference in phase |

The second row is stricter because a number printed on one side only is often a related study's. A pair is not joined by rule if either record is tied as strongly to a second record of the other registry, or if only one of the two calls itself a sub-study.

**3. Have a model read the rest.** Claude Opus 5.5 gets both records side by side (titles, sponsors, protocol codes, design, conditions, treatments, countries, dates, size and printed numbers) and our definition of one trial. It answers same, different or unsure, with its confidence. Only "same" with high confidence joins two records. Pairs that have nothing in common but a near title go through a small model first, Claude Haiku 5.5, which drops the plainly different ones.

**4. Ask a second model when the first is fairly sure.** GPT-6 Astra, from another company, reads the pairs that Opus called the same with medium confidence. They join only if it says "same" with high confidence and no sister trial looks as likely.

**5. Check the whole group.** A trial holds at most five registrations and at most one from each registry. Two records that were judged different never end up in one trial through a third. And a third registry's record can't be the only thing that links a ClinicalTrials.gov trial to an ISRCTN one.

**6. If it is still open, wait.** A new record that may belong to a trial we already have is left out until that is settled. A trial that is missing for now is easier to fix than one that is there twice.

Titles alone never join two records. All of this runs every night on new and changed records, and the [code is public](https://github.com/ourresearch/openalex-walden/tree/main/notebooks/clinical_trials/sources/registry_pairs).

## How often it is right

**Joins by printed number.** We read 100 pairs that our first rule had joined between ISRCTN and ClinicalTrials.gov, and 95 were right. The five wrong ones had all printed a related study's number. One was a British trial of exercise for people with chronic kidney disease ([ISRCTN36489137](https://www.isrctn.com/ISRCTN36489137)) that prints the number of a study of [handgrip exercise before dialysis](https://clinicaltrials.gov/study/NCT01061008). We made the rule stricter, drew 100 new pairs, and all 100 were right.

**Joins by protocol code.** Some records that share a protocol code and most of the title also print their ClinicalTrials.gov number, so we could check the one against the other. They led to the same trial for 419 of 426 British records and 38 of 38 Canadian ones. The model then read 260 more such joins from Canada and Taiwan, and called all 260 the same trial.

**The model on known answers.** We gave it pairs whose answer we knew, with the number that gives it away removed or a wrong one put in.

| Pairs | Really the same: joined | Really different: joined |
|---|---:|---:|
| ISRCTN and ClinicalTrials.gov | 40 of 40 | 0 of 50 |
| Other registries, many in two languages | 74 of 85 | 0 of 81 |

It called 10 of the other 11 the same with medium confidence, which is why there is a second reader. Alone, the second reader joined 82 of those 85, and 1 of the 81.

**The whole thing, with the numbers hidden.** This is the hardest test, and the closest to what happens to a record that prints no number. We took 341 records that print a ClinicalTrials.gov number, nearly all of them Swiss or Argentine and so mostly in German, French or Spanish. We chose 141 of them because a sister trial looks much like theirs. We removed the number and ran the steps above.

| What happened | Records |
|---|---:|
| Joined the trial whose number it prints | 241 |
| Joined another trial | 6 |
| Left to wait | 51 |
| Started a trial of its own | 43 |

We read the six, and in each the join is right and the printed number is a related study's. One is a [Swiss record](https://www.humanforschung-schweiz.ch/en/trial-search/study-detail/44869) titled LEAP-003, a trial of two cancer drugs. It prints the number of [LEAP-004](https://clinicaltrials.gov/study/NCT03776136). We joined it to [LEAP-003](https://clinicaltrials.gov/study/NCT03820986).

So we found no wrong join among 247. With that many, the true error rate is very likely under about 1 in 80 for records like these.

The last row is the price. Nearly all of those 43 records, about 1 in 8, would have become a second copy of a trial we already hold. (We looked up 12 of them, and all 12 would.) In nearly all of them the model never saw the right trial, because other titles were nearer. One is a [Swiss record](https://www.humanforschung-schweiz.ch/en/trial-search/study-detail/60873) called just "PEERLESS-Studie".

**Looking harder for duplicates.** So before we add a registry, we take a sample of the records that would become new trials and search for each one with more effort. A model writes the searches, in English, for ClinicalTrials.gov's own search and for ISRCTN, and reads what comes back. To know whether that search can be trusted, we first ran it on records whose trial we knew, with the number hidden:

| Registry | Its trial was found |
|---|---:|
| Switzerland (HumRes) | 60 of 60 |
| Canada (Health Canada) | 38 of 38 |
| Germany (DRKS) | 27 of 28 |
| France (ECLAIRE) | 59 of 60 |
| Argentina (RENIS) | 58 of 60 |

Every pair and verdict behind these tables is in [benchmarks/data/grouping](../benchmarks/data/grouping), except the counts of 426 and 38 records, which we took in our own database. `python3 benchmarks/score.py` counts the rest again.

## Which registration speaks for the trial

A trial's record shows one registration's title, status, dates and size, and never a mix of two. ClinicalTrials.gov's comes first when there is one, because its records are the most detailed and papers cite its numbers most. Next comes the earliest registration in a registry that describes whole trials, such as ISRCTN or Germany's. A national registry's notice, which often describes only its own country's part, leads only when nothing else registers the trial.

## When we get it wrong

A grouping is our judgment, so a trial has an OpenAlex ID of its own, such as [R1000193825](https://api.openalex.org/clinical-trials/R1000193825) for RECOVERY. If two trials turn out to be one, the newer ID redirects to the older. If a registration was joined by mistake, it leaves with the ID it had before, or a new one. An ID is never given to another trial.

Known weak spots:

- **Duplicates.** A national record that prints no number and has a short or unusual title can become a second copy of a trial, as above.
- **Trials that wait.** A record that can't be told from its sister trials is left out until something settles it.
- **Twins in one registry.** Two records of one trial inside the same registry stay two trials, even when they are the same study.
- **Registrations we don't hold.** A trial can print the number of a registry we don't load. We keep the number and make no record from it.

If you find two records that should be one trial, or one that should be two, open an issue in this repository with the registry numbers.
