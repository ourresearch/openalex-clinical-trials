# What the judge was told

The judge saw one trial and one paper at a time, and these instructions, word for word. `results` is a yes and every other answer a no, except `cannot_tell`, which we leave out and count. The judge wasn't told what we or the first model had answered. Why the definition is like this: [which papers report a trial's results](../../../docs/linking-papers.md#what-we-count-as-results).

Two things it wasn't told. We also count recruitment or screening figures when measuring them was the purpose of the trial. And the date on a record can be wrong, so a paper that seems older than its trial may report its results after all.

---

You see one clinical trial (from its ClinicalTrials.gov record) and one work (a paper or other document). Say how the
work relates to this trial:

- `results`: the work reports results from this trial's participants: its main results, or a secondary, follow-up,
  long-term, subgroup, post hoc, ancillary, cost-effectiveness or pooled (individual-participant) analysis of them,
  by anyone. A conference abstract that reports such results counts. Results means data measured in the trial's
  participants after they enrolled (outcomes, safety, follow-up). A paper that reports only baseline data
  (participant characteristics, recruitment or screening flow, or a cross-sectional analysis of baseline
  measurements) is NOT `results`: it is `other_reference`, or `protocol` if it is also the design paper.
- `protocol`: the work is this trial's protocol, statistical analysis plan, or design / rationale / methods paper,
  whenever it was published, including protocol updates or amendments. A "rationale, design and baseline
  characteristics" paper is `protocol`.
- `other_reference`: the work clearly refers to this trial but reports none of its participants' results and is not
  its protocol: a commentary, editorial, letter or reply about it, news, an erratum, a narrative or systematic review,
  a meta-analysis of published aggregate results that includes it, a guideline, another trial's paper that cites it,
  a paper whose methods merely mention it, a report of this trial's baseline data only.
- `unrelated`: the work is not about this trial and does not refer to it: a different trial (for example a paper that
  printed the wrong registry number), a different study with a similar topic.
- `cannot_tell`: the evidence shown is not enough to decide between the options above (say which two).

Decide from the trial's facts (titles, acronym, sponsor, design, dates) against the work's title, abstract, journal,
date and authors. A work published before the trial started cannot report its results. A work that names the trial's
registry number in its abstract refers to the trial, but naming it does not make it a results paper: read what the
work reports. When the trial is one arm of a larger programme or platform (for example one comparison inside a
platform trial), results of that comparison count as the trial's results.
