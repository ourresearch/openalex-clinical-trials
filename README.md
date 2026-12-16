# OpenAlex clinical trials

How [OpenAlex](https://openalex.org) turns the records of clinical trial registries into one open index of trials, and why we made the choices we did. The [help page](https://help.openalex.org/data/clinical-trials/) says what each field means. This repository holds the whole argument behind the choices, for the people who would have chosen differently, and the data to check it.

OpenAlex starts with eight registries: ClinicalTrials.gov, Britain's ISRCTN, and those of Germany (DRKS), France (ECLAIRE), Switzerland (HumRes), Argentina (RENIS), Canada (Health Canada) and Taiwan. The crosswalks here cover about 40 more, because we wanted lists that will still fit when we add them.

## The choices

| Question | What we chose | The argument |
|---|---|---|
| Which list of **trial statuses**? | ClinicalTrials.gov's eight, exactly as they are | [Why, and why not the World Health Organization's](docs/trial-statuses.md) |
| Which list of **treatment types** (registries say intervention types)? | ClinicalTrials.gov's eleven, exactly as they are | [Why, and why not ICH M11's or CDISC's](docs/intervention-types.md) |
| When does a paper **report a trial's results**? | When it says what was measured in the participants after they enrolled. Rules or a model check every paper we link | [How, and how often it is right](docs/linking-papers.md) |
| When are two **registrations one trial**? | When they share a number or a code and the rest agrees, or when a model has read both and is sure | [How, and how often it is right](docs/grouping-registrations.md) |

**We use other people's lists.** OpenAlex covers many registries, and each has its own words. We could have written a list that fits them all a little better. It would have been one more list for everybody to map to. So for both vocabularies we took the one that a public body maintains. The registries that use it hold more records than those of any other list we found.

**We say that a paper reports a trial's results only when that is very likely.** Many papers print a trial's number and report something else: a review, a protocol, a later trial. So every paper we link to a trial is checked. A second model read samples and agreed with about 98 in 100 of our yeses. The price is that we say no to some papers that do report results, about 1 in 8 of them. [The details](docs/linking-papers.md#how-often-it-is-right) say how we know, and how we compare with people who searched by hand.

**We would rather miss a match than join two different trials.** To test that, we hid the printed trial number on 343 national records. 266 joined a trial. Eight of those joined another trial than the one they print, and when we read them, all eight were right. The price is in the rest: 69 were left out until something settles them, and 8 started a trial of their own, each a second copy of one. Before a record starts a trial, the nightly build now gives it one more look, which this test didn't include. [The details](docs/grouping-registrations.md#how-often-it-is-right) say what this does and doesn't show.

**We leave a field empty when the record doesn't settle it.** Some registries' words don't say [which status a trial has](docs/trial-statuses.md#what-the-list-cant-say), and five of the eight registries state [no treatment type](docs/intervention-types.md#which-trials-have-no-type).

## The crosswalks

[crosswalks/](crosswalks/) compares every word we found with ours: the status words of 47 registries and portals, the treatment types of the 23 registries that state them, and the terms of the international standards. A word that could mean two of ours maps to none, with a note on why. They come as CSV for reading and JSON for code, and the [data dictionary](crosswalks/README.md) explains the columns.

In the API, each status and type carries its matches in other standards as `standard_terms`:

```
https://api.openalex.org/trial-statuses/terminated
https://api.openalex.org/intervention-types/biological
```

## Find trials

```
https://api.openalex.org/clinical-trials?filter=status.id:recruiting
https://api.openalex.org/clinical-trials?group_by=status.id
https://api.openalex.org/clinical-trials/isrctn:ISRCTN50189673
https://api.openalex.org/clinical-trials/nct:NCT03887455?select=display_name,cited_by_count,results_works
```

## Check our numbers

```
python3 benchmarks/score.py      # standard library only, about a second
```

It checks that the crosswalks only use values on our lists, and recounts the main numbers in the documents from the files in [benchmarks/data](benchmarks/README.md). That page also lists the numbers you can't recount from here.

The code that reads the registries, groups their records and links the papers is in [openalex-walden](https://github.com/ourresearch/openalex-walden/tree/main/notebooks/clinical_trials), with the rest of OpenAlex's pipeline.

## Tell us we're wrong

Open an issue. The most useful ones name a registry and a word we have read wrongly, two registry numbers that should be one trial (or shouldn't), or a trial and a paper we have linked wrongly.

## License and credits

The code is MIT. Our own writing and data are CC0. The registries' and standards' own words stay theirs: [LICENSE](LICENSE) says which. The definitions of the statuses and types are the US National Library of Medicine's, a work of the US government.

This is version 1.0.0, from December 2026. Counts are from that month. [CHANGELOG](CHANGELOG.md) lists what changes.
