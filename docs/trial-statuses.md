# Which list of trial statuses OpenAlex uses, and why

A clinical trial can stop recruiting because it finished, because it was stopped early, or because it has all its participants and is still following them. People who search for trials need to tell these apart. So OpenAlex uses ClinicalTrials.gov's eight recruitment statuses, exactly as they are, rather than the World Health Organization's five, which put all three under "Complete".

The choice has a cost. Some registries say only that recruiting is over, and none of the eight means that. When we can't tell which status applies, we leave it empty and keep the registry's own words.

A list like this is hard to change once people build on it. So before choosing we read the status lists of [47 trial registries and registry portals](../crosswalks/trial-statuses.csv), which use about 190 different words and phrases between them (341 entries in the crosswalk, since many registries share words like "Recruiting"), and the [standards](../benchmarks/data/trial-statuses/standards.csv) written by health, regulatory and data bodies. We wanted a list that somebody else maintains and that others already use. We read everything on 12 and 13 December 2026 unless a link says otherwise, and the counts are from those days.

## The list

The US National Library of Medicine maintains the list and calls it [Overall Recruitment Status](https://clinicaltrials.gov/policy/protocol-definitions). Whoever registers a trial picks one of the eight. For the trials that [US reporting rules](https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol1/pdf/CFR-2025-title42-vol1-sec11-64.pdf) cover, it must be updated within 30 days of a change.

Here is each status with a real trial, and its share of the [514,297 trials on ClinicalTrials.gov](../crosswalks/trial-statuses.csv) that have a current one:

| Status | A real trial | Share |
|---|---|---:|
| Not yet recruiting | [Baby wraps treated with insecticide](https://clinicaltrials.gov/study/NCT07773350), against malaria | 6% |
| Recruiting | [RECOVERY](https://clinicaltrials.gov/study/NCT04381936), the British COVID-19 trial, still going | 13% |
| Enrolling by invitation | [Brain scans in Alzheimer's disease](https://clinicaltrials.gov/study/NCT05617014): only people it invites | 1% |
| Active, not recruiting | [Lecanemab](https://clinicaltrials.gov/study/NCT03887455), an Alzheimer's drug: full, and still following its patients | 4% |
| Completed | [Moderna's COVID-19 vaccine](https://clinicaltrials.gov/study/NCT04470427) | 66% |
| Suspended | [Delirium in care homes](https://clinicaltrials.gov/study/NCT03718156): COVID-19 stopped it, and it may start again | under 1% |
| Terminated | [Aducanumab](https://clinicaltrials.gov/study/NCT02477800), another Alzheimer's drug: stopped early for good | 7% |
| Withdrawn | [A flu vaccine](https://clinicaltrials.gov/study/NCT07340047): called off before anyone joined | 3% |

Each status is an entity in OpenAlex with its own ID, such as `https://openalex.org/trial-statuses/recruiting`.

The list is stable. The same eight values have stood since [October 2007](https://web.archive.org/web/20071009043009/http://prsinfo.clinicaltrials.gov/definitions.html), when "Active, not recruiting" and "Enrolling by invitation" replaced the [earlier](https://web.archive.org/web/20070913190252/http://prsinfo.clinicaltrials.gov/definitions.html) "No longer recruiting". Their definitions were last reworded in [January 2017](https://web.archive.org/web/20170120113127/http://prsinfo.clinicaltrials.gov/definitions.html), to match a [federal rule](https://www.govinfo.gov/content/pkg/FR-2016-09-21/html/2016-22129.htm) that names them.

## Why not the World Health Organization's list

The WHO's list answers a narrower question than the one we need answered. It is part of the [data set that the WHO asks every registry to collect](https://www.who.int/tools/clinical-trials-registry-platform/network/who-data-set), and it says whether a trial is recruiting: Pending, Recruiting, Suspended, Complete or Other. Registries in [Iran](https://irct.ir/search/advanced), [Indonesia](https://ina-crr.kemkes.go.id/en/studi), [Cuba](https://web.archive.org/web/20251209172715/https://rpcec.sld.cu/en/by-recruitment) and [Lebanon](https://lbctr.moph.gov.lb/Files/User%20Guide.pdf) follow it closely.

"Complete" there means that participants are no longer being recruited or enrolled. That is a sound answer to the WHO's question, but it doesn't say how a trial ended, or whether it has. Here are three trials of Alzheimer's drugs under each definition:

| Trial | ClinicalTrials.gov's status | Under the WHO's definition |
|---|---|---|
| [Aducanumab](https://clinicaltrials.gov/study/NCT02477800), stopped early in 2019 | Terminated | Complete |
| [Donanemab](https://clinicaltrials.gov/study/NCT05108922), ran to its end in 2023 | Completed | Complete |
| [Lecanemab](https://clinicaltrials.gov/study/NCT03887455), still following patients | Active, not recruiting | Complete |

On ClinicalTrials.gov, [about 395,000 trials](../crosswalks/trial-statuses.csv) have one of those three statuses. Under the WHO's list, somebody who asked for completed trials would also get trials that were stopped early and trials that are still treating people.

The two lists don't conflict. The authors of the US rule wrote that their definition is [consistent with the WHO's](https://www.govinfo.gov/content/pkg/FR-2016-09-21/html/2016-22129.htm). Seven of the eight fit inside one of the WHO's four named values, and Withdrawn would be its "Other". Our [crosswalk](../benchmarks/data/trial-statuses/standards.csv) gives the matches, so anyone who needs the WHO's words can work them out from ours. From "Complete" alone, nobody can work out which of the three it was.

## Who else uses it

Other registries, and other people who combine registries, already use this list or make the same distinctions.

[Germany's](https://drks.de/search/en), [Thailand's](https://web.archive.org/web/20230321103028/https://www.thaiclinicaltrials.org/public/pages/search.php) and [Pakistan's](https://ctr.dra.gov.pk/ctr?advance=true) registries each have a status for every one of the eight. Pakistan's regulator says it [adapted the US registry](https://www.dra.gov.pk/therapeutic-goods/clinical-trials-oversight/clinical-trials-registry/).

[South Korea's](https://web.archive.org/web/20240713031335/https://cris.nih.go.kr/cris/resources/file/explain_en.pdf) has seven of the eight, with nearly the same definitions. [Australia and New Zealand's](https://web.archive.org/web/20231118073237/https://www.anzctr.org.au/docs/ANZCTR%20Data%20field%20explanation.pdf?t=133) current list has the same seven, with "Stopped early" for Terminated. [Japan's largest registry](https://web.archive.org/web/20220118232026/https://center6.umin.ac.jp/cgi-open-bin/ctr_e/index.cgi?function=02) and the [Pan African](https://pactr.samrc.ac.za/Search_v2.aspx) one match seven as well. The count for every registry is in [adoption.csv](../benchmarks/data/trial-statuses/adoption.csv), which also counts older words still found on records.

Three open-source projects that merge registries have had to make this choice too. [ECRIN's index](https://github.com/ecrin-github/mdr-backend) of European and other trials, [GregoryAI](https://github.com/brunoamaral/gregory-ai/blob/main/docs/trials-field-normalization.md) and [ctreg](https://github.com/kimmingul/ctreg) all start from this list and add a few words of their own for records that don't fit. None of the three chose the WHO's.

The list is also used outside registries. [Schema.org](https://schema.org/MedicalStudyStatus), the vocabulary that search engines read from web pages, has the same eight and adds two about results. [Wikidata](https://www.wikidata.org/wiki/Property:P8005) has them too, and names ClinicalTrials.gov as the source.

ClinicalTrials.gov is also where most trials already have a status. It holds [about 615,000 records](https://clinicaltrials.gov/api/v2/stats/size). The next largest registry, [China's](https://web.archive.org/web/20261024092900/https://www.chictr.org.cn/recruitmentstatusprojEN.html), held about 133,000 in October 2026.

## Why not the others

The other standards can say what we need, but they say more than most registries can tell us, or say it twice.

**FHIR**, HL7's standard for exchanging health records, comes closest. Its release 5 (R5) has a code system for this, [ResearchStudyStatus, with 17 codes](https://hl7.org/fhir/R5/codesystem-research-study-status.html), and it fits registries' words at least as well as ClinicalTrials.gov's list does. R5 added five of ClinicalTrials.gov's statuses that [release 4](https://hl7.org/fhir/R4/codesystem-research-study-status.html) didn't have, and kept its own earlier codes beside them.

So some of its codes overlap. "Active" means open for accrual, which takes in both "Recruiting" and "Enrolling by invitation". "Administratively Completed" and "Terminated" are both for studies that ended early and won't resume. If we used it, somebody looking for trials that were stopped early would have to know to ask for both. France's is the only registry we found that [publishes FHIR statuses](https://eclaire-api.sante.gouv.fr/R4/ResearchStudy/2017-A01490-53), from release 4.

**CTIS**, the European Union's registry, has [12 values](https://www.ema.europa.eu/en/documents/other/clinical-trial-information-system-ctis-public-portal-summary_en.pdf), made for following a trial through authorization. It separates "Authorised, recruiting" from "Ongoing, recruiting" by whether the first participant has joined, which most registries don't report. And it has one word, "Ended", both for trials that ran their course and for trials that stopped early.

**The NCI Thesaurus**, kept by the US National Cancer Institute, has terms for these statuses, such as [Completed Clinical Study](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C70756). We found no closed list of them to adopt, so [our crosswalk](../benchmarks/data/trial-statuses/standards.csv) links to the terms instead.

**A list of our own** could fill the gaps described below. It would also be one more list for everyone else to map to.

## How well each list fits

ClinicalTrials.gov's list and FHIR R5's each keep the meaning of about seven in ten of the records we tested. The WHO's covers more records when every registry is counted, and keeps the meaning of fewer. How many fewer depends on two choices that we made in scoring, described below, so this test isn't why we chose the list.

We tested the lists like this. We described each registry's word as the set of situations a trial can be in when the registry uses it. There are [18 situations](../benchmarks/data/trial-statuses/states.csv), such as "recruiting, nobody enrolled yet" and "closed to new participants, follow-up only". Then we asked two questions of each list:

- **Can it represent the word?** Yes, if all of the word's situations fall inside one of the list's values.
- **Does it keep the meaning?** Yes, if that value covers the same situations and no others.

We forgave one difference, for every list. Some registries count trials that recruit by invitation as recruiting and some count them apart, so that difference alone never fails a word. On ClinicalTrials.gov, such trials are 7% of those open to participants.

We scored every value that says where a trial stands. That leaves out the WHO's "Other", which has no meaning of its own, and FHIR's "overall-study", which marks the dates of a whole study.

The first table is for the registries other than ClinicalTrials.gov that OpenAlex loads first. Six of them have a count for each status: Britain's, Germany's, France's, Switzerland's, Argentina's and Canada's, with 70,665 records. The seventh, Taiwan's, has none in the file we load.

| List | Can represent | Keeps the meaning |
|---|---:|---:|
| ClinicalTrials.gov, 8 values | 71% | 71% |
| WHO, 5 values | 72% | 16% |
| FHIR R5, 17 codes | 71% | 71% |
| CTIS, 12 values | 56% | 4% |

Our list can't represent the other 29%, about 20,300 records, and no list gets past 72%. These are the records, by what their registry's word leaves out:

| Records | Whose | What we can't tell |
|---:|---|---|
| 9,860 | Canada's, all of them | Anything about recruiting: the word says what the regulator was told |
| 6,813 | France's "En cours, Recrutement en attente" | Whether a trial that is under way is recruiting: no recruiting dates were filed |
| 2,352 | France's extended, archived, expired and abandoned trials | Whether the trial ever began, or how it ended |
| 895 | Britain's "Stopped" | Whether anyone had joined (123 of them report participants, and become Terminated) |
| 242 | Switzerland's "recruitment completed" | Whether the trial is over |
| 137 | Argentina's "Suspendido" | Whether the trial may start again: it is also used for trials stopped for good |

The second table is for all 18 registries with a count for each status, ClinicalTrials.gov left out: 317,068 records.

| List | Can represent | Keeps the meaning |
|---|---:|---:|
| ClinicalTrials.gov, 8 values | 75% | 73% |
| WHO, 5 values | 87% | 52% |
| FHIR R5, 17 codes | 75% | 73% |
| CTIS, 12 values | 35% | 12% |

The test has limits:

- The sets are our own reading of each registry's definitions, and some registries publish none.
- **The exception for invitation helps our list.** Without it, FHIR R5 beats our list on both questions, because its "Active" covers both kinds of recruiting. Most of our list's drop in the second table is China's 45,876 recruiting trials.
- **Britain's statuses are mostly worked out from dates,** by us, as [described below](#how-often-registries-agree). Its 25,221 Completed trials are half of what our list keeps in the first table. Without the statuses that come from dates, 42,496 records are left there, most of them from Canada and France.

Here is how much those two choices matter. Each cell gives the share that the list can represent, then the share whose meaning it keeps:

| First table | ClinicalTrials.gov | WHO | FHIR R5 |
|---|---:|---:|---:|
| As scored above | 71%, 71% | 72%, 16% | 71%, 71% |
| No exception for invitation | 67%, 67% | 72%, 10% | 71%, 71% |
| No British statuses from dates | 52%, 52% | 53%, 22% | 52%, 52% |
| Neither | 45%, 45% | 53%, 16% | 52%, 52% |

| Second table | ClinicalTrials.gov | WHO | FHIR R5 |
|---|---:|---:|---:|
| As scored above | 75%, 73% | 87%, 52% | 75%, 73% |
| No exception for invitation | 56%, 54% | 87%, 51% | 75%, 73% |
| No British statuses from dates | 72%, 70% | 86%, 57% | 72%, 71% |
| Neither | 52%, 49% | 86%, 56% | 72%, 71% |

In the last row, the WHO's list keeps the meaning of more records than ours does. There are other limits too:

- China's registry is 42% of the second table. If every registry counts equally, ClinicalTrials.gov's list keeps the meaning of 59% and the WHO's 41%.
- We found no count for each status for most registries, India's, Iran's and Japan's largest among them, so they aren't in the second table.
- Two registries count some records more than once. The EU's [older register](https://www.clinicaltrialsregister.eu/ctr-search/search) counts a trial under each status its countries give it, and Kenya's counts stopped trials under their approval too.
- We left out the WHO's search portal and a Canadian one, because both show other registries' records.

So the test doesn't pick our list. On the strictest scoring, FHIR R5 does better on both questions, and so does the WHO's list in the second table. We ruled out the WHO's because of what "Complete" merges, as shown above with the three Alzheimer's trials. We chose ClinicalTrials.gov's over FHIR's because it has one word for each meaning, and because many more registries and projects already use it.

The figures for each registry are in [fit.csv](../benchmarks/data/trial-statuses/fit.csv), and [a short script](../benchmarks/score_fit.py) recomputes all four tables.

## What the list can't say

Three kinds of record get no status from us, beyond the ones in the table above that say nothing about recruiting.

**"Recruiting is over, and that's all we know."** A Swiss study of [caffeine and teenagers' sleep](https://www.humanforschung-schweiz.ch/en/trial-search/study-detail/58864) says only "recruitment completed". It may be finished, or it may still be following its teenagers. About 240 Swiss records say this. So do about 16,000 in the [Dutch registry](https://onderzoekmetmensen.nl/en/search), which OpenAlex doesn't load yet.

**"It's over, but we don't know how."** Canada's "Closed" covers trials that ran their course and trials that were stopped early. China's "Completed" does too, because that registry has no word for an early end.

**"Nobody has checked lately."** ClinicalTrials.gov marks an open trial [Unknown](https://clinicaltrials.gov/study-basics/glossary) when its end date has passed and nobody has confirmed its status for two years. That is about 99,000 trials, one in six. Nobody can pick Unknown on the form, because the site works it out. So we don't treat it as a status: we leave `status` empty and keep the last one stated in `last_known_status`.

These gaps matter when you count. A filter for completed trials misses the ones whose registry doesn't say how they ended, and the trials known only from a registry that speaks for one country (rule 3 below).

We could have added statuses of our own for these cases. Then it would no longer be somebody else's list, and everyone who uses ClinicalTrials.gov's would have to learn where ours differs.

## How other registries' words fit

The [crosswalk](../crosswalks/trial-statuses.csv) covers every registry list we read. It goes by what each registry means, because the same word can mean different things. "Complete" means recruiting is over in [Indonesia](https://ina-crr.kemkes.go.id/en/studi), and that the whole study is over in [Japan's newer registry](https://www.mhlw.go.jp/content/10800000/000659474.pdf). India says "Completed" only [once the data are analyzed](https://ctri.nic.in/Clinicaltrials/CTRI_Dataset_and_Description.pdf).

| Registry | Its words | Ours |
|---|---|---|
| Britain (ISRCTN) | No longer recruiting | Active, not recruiting |
| Germany (DRKS) | Recruiting withdrawn (before recruiting started) | Withdrawn |
| France (ECLAIRE) | Terminée (Fin anticipée), as on [this breast tumor study](https://eclaire-api.sante.gouv.fr/R4/ResearchStudy/2017-A01490-53) | Terminated |
| Argentina (RENIS) | Activo no incorporando | Active, not recruiting |
| Switzerland (HumRes) | recruitment completed | left empty |

We follow six rules, and two more for Argentina:

1. **If a word doesn't settle which status it is, we state none.** Britain's "Stopped" doesn't say whether anyone had joined. It becomes Terminated only when the record reports participants. There is one exception: a registry's plain "Recruiting" becomes our Recruiting, even where it might include a few trials that recruit by invitation.
2. **We always keep the registry's own words,** in `raw_status` on each registration.
3. **A status that describes one country stays with that country.** The French, Swiss, Argentine, Canadian and Taiwanese registries describe the part of a trial in their own country. When the trial is also registered as a whole elsewhere, the trial's status comes from there. When it isn't, the trial has no status of its own, unless the record says that it speaks for the whole trial.
4. **When registrations of one trial disagree, one of them leads.** That is ClinicalTrials.gov's if there is one, and otherwise the earliest in a registry that describes whole trials. Every registration keeps its own status, so the disagreement stays visible.
5. **Old statuses expire.** We apply an approximation of ClinicalTrials.gov's two-year rule to every other registry: if a trial's end date has passed and its record hasn't been updated for two years, we leave an open status empty. ClinicalTrials.gov goes by the date when the status was last verified. We go by the record's last update.
6. **An ending that we worked out from dates expires too.** Britain's Completed comes from a planned end date. If the record was never updated after that date, and the date is more than two years past, we leave it empty.

Argentina's file has no update dates, so rule 5 can't work there. Instead we use its open statuses only for trials that began in the last five years. And we don't use "Activo incorporando pacientes" (active and recruiting) for observational studies or ones that the health ministry funds, because the registry's [manual](https://sisa.msal.gov.ar/sisadoc/docs/050104/instructivo_renis_septiembre_2024.pdf) tells those registrants to pick it whatever the study's state.

The crosswalk marks how each outside term compares with ours, in the words of the [SKOS](https://www.w3.org/TR/skos-reference/#mapping) standard: exact, close, narrow (theirs is narrower), broad (theirs is wider) or related (they overlap). The matches to other standards are also in the API, in each status's `standard_terms`.

## How often registries agree

When a trial is in two registries, we can check whether our crosswalk gives both the same status. A difference doesn't show which registry is right, since one of them may simply be out of date.

About 1,200 trials that the British registry calls Completed are also on ClinicalTrials.gov with a current status, and [91% are Completed there too](../benchmarks/data/trial-statuses/agreement.csv). "No longer recruiting" does worse. Of 111 trials, 60% are Active, not recruiting on ClinicalTrials.gov, and 30% still say Recruiting.

The British registry's data gives no status for most trials, only dates, as on [RECOVERY's record](https://www.isrctn.com/api/query/format/default?q=ISRCTN50189673). We work the status out from those dates, so a trial becomes Completed when its planned end date passes. For about 2,300 of its 25,000 completed trials, we found no update after an end date that is now more than two years past, and rule 6 leaves them empty.

France's plain "Terminée" (ended) becomes Completed, because the registry has a separate word for an early end. We checked 106 French trials that are also on ClinicalTrials.gov, and estimate from them that about 84% of these are Completed there and 12% are Terminated.

## If the list changes

We compare our list with [ClinicalTrials.gov's machine-readable one](https://clinicaltrials.gov/api/v2/studies/enums) every night, and look for registry words that we haven't placed yet. If the National Library of Medicine adds a status, we will add it. If it drops one, our ID will stay and be marked as retired, so that links to it keep working.

That check sees new words. It won't notice a registry that keeps a word and changes what it means. If you see that, or think we have read a word wrongly, open an issue in this repository and name the registry and the word.
