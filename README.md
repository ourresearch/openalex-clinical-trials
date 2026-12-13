# OpenAlex clinical trials

How [OpenAlex](https://openalex.org) turns the records of clinical trial registries into one open index of trials, and why we made the choices we did. The [help page](https://help.openalex.org/data/clinical-trials/) says what each field means. This repository holds the whole argument behind the choices, for the people who would have chosen differently, and the data to check it.

> **Everything is here:** why we use each list, how 47 registries' words map to ours, how we decide that two registrations are one trial, every verdict behind our accuracy numbers, and a script that recounts them.

## The choices

| Question | What we chose | The argument |
|---|---|---|
| Which list of **trial statuses**? | ClinicalTrials.gov's eight, exactly as they are | [Why, and why not the World Health Organization's](docs/trial-statuses.md) |
| Which list of **treatment types**? | ClinicalTrials.gov's eleven, exactly as they are | [Why, and why not ICH M11's or CDISC's](docs/intervention-types.md) |
| When are two **registrations one trial**? | When they share a number or a code and agree, or when a model has read both and is sure | [How, and how often it is right](docs/grouping-registrations.md) |

**We use other people's lists.** OpenAlex covers many registries, and each has its own words. We could have written a list that fits them all a little better. It would have been one more list for everybody to map to. So for both vocabularies we took the one that a public body maintains and that most trials are already described with.

**We join two records only when we are sure.** On 341 national records with their printed trial number hidden, 247 joined a trial and we found no wrong join. The price is that some duplicates get through: 43 of the 341 would have started a trial of their own.

## The crosswalks

[crosswalks/](crosswalks/) maps every word we found to ours: the status words of 47 registries and portals, the treatment types of the 23 that state them, and the terms of the international standards. Each has a note where the meaning isn't obvious. They come as CSV for reading and JSON for code, and the [data dictionary](crosswalks/README.md) explains the columns.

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
```

## Check our numbers

```
python3 benchmarks/score.py      # standard library only, about a second
```

It checks that every word in the crosswalks leads to a value on our lists, and recounts the numbers in the documents from the files in [benchmarks/data](benchmarks/README.md).

The code that reads the registries and groups their records is in [openalex-walden](https://github.com/ourresearch/openalex-walden/tree/main/notebooks/clinical_trials), with the rest of OpenAlex's pipeline.

## Tell us we're wrong

Open an issue. The most useful ones name a registry and a word we have read wrongly, or two registry numbers that should be one trial (or shouldn't).

## License and credits

Code: MIT. Data: CC0. See [LICENSE](LICENSE). The definitions of the statuses and types are the US National Library of Medicine's, a work of the US government.
