# Which list of trial statuses OpenAlex uses, and why

OpenAlex uses ClinicalTrials.gov's eight recruitment statuses, exactly as they are. This page explains the choice for anyone who would have chosen differently, above all anyone who would have chosen the World Health Organization's list.

A list like this is hard to change once people build on it. So before picking one we read the status lists of 47 trial registries and registry portals, and the standards written by health, regulatory and data bodies. We wanted a list that somebody else maintains and that many people already use, so that we wouldn't add one more competing standard. Everything here was read on 12 and 13 December 2026 unless a link says otherwise.

## What a trial status is

A status says where a trial stands. In 2019 Biogen stopped a trial of the Alzheimer's drug aducanumab, with 1,653 people in it, because it looked unlikely to show that the drug worked. Its record on ClinicalTrials.gov, the US registry, says [Terminated](https://clinicaltrials.gov/study/NCT02477800). A trial of a rival drug, lecanemab, has all its patients and is still following them. Its record says [Active, not recruiting](https://clinicaltrials.gov/study/NCT03887455).

With a status, somebody can ask for the trials that are looking for patients now, or count how many trials of a drug were stopped early.

Every registry has its own words for this. The ones we read use more than 180 between them. Germany's says "Recruiting stopped (after recruiting started)" where the US one says "Terminated". OpenAlex needs one list that all of them can be read into.

## The list

The US National Library of Medicine keeps the list and calls it [Overall Recruitment Status](https://clinicaltrials.gov/policy/protocol-definitions). Whoever registers a trial picks one of the eight, and [US rules](https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol1/pdf/CFR-2025-title42-vol1-sec11-64.pdf) say to update it within 30 days of a change. Here is each one with a real trial, and its share of the 514,297 trials on ClinicalTrials.gov that have a current status:

| Status | A real trial | Share |
|---|---|---:|
| Not yet recruiting | [Baby wraps treated with insecticide](https://clinicaltrials.gov/study/NCT07773350), against malaria | 6% |
| Recruiting | [RECOVERY](https://clinicaltrials.gov/study/NCT04381936), the British COVID-19 trial, still going | 13% |
| Enrolling by invitation | [Brain scans in Alzheimer's disease](https://clinicaltrials.gov/study/NCT05617014): only people it invites | 1% |
| Active, not recruiting | [Lecanemab](https://clinicaltrials.gov/study/NCT03887455): full, and still following its patients | 4% |
| Completed | [Moderna's COVID-19 vaccine](https://clinicaltrials.gov/study/NCT04470427) | 66% |
| Suspended | [Delirium in care homes](https://clinicaltrials.gov/study/NCT03718156): COVID-19 stopped it, and it may start again | under 1% |
| Terminated | [Aducanumab](https://clinicaltrials.gov/study/NCT02477800): stopped early for good | 7% |
| Withdrawn | [A flu vaccine](https://clinicaltrials.gov/study/NCT07340047): called off before anyone joined | 3% |

Each status is an entity in OpenAlex with its own ID, such as `https://openalex.org/trial-statuses/recruiting`, in the way that Sustainable Development Goals are.

The list is stable. It took its present form between [September](https://web.archive.org/web/20070913190252/http://prsinfo.clinicaltrials.gov/definitions.html) and [October 2007](https://web.archive.org/web/20071009043009/http://prsinfo.clinicaltrials.gov/definitions.html), when "No longer recruiting" gave way to "Active, not recruiting" and "Enrolling by invitation". The same eight values stand today. Their definitions were last reworded in [January 2017](https://web.archive.org/web/20170120113127/http://prsinfo.clinicaltrials.gov/definitions.html), to match a [federal rule](https://www.govinfo.gov/content/pkg/FR-2016-09-21/html/2016-22129.htm) that names them. The list is also free to copy, because it is [a work of the US government](https://clinicaltrials.gov/about-site/terms-conditions).

## Who else uses it

**Other registries.** [Germany's](https://drks.de/search/en), [Thailand's](https://web.archive.org/web/20230321103028/https://www.thaiclinicaltrials.org/public/pages/search.php) and [Pakistan's](https://ctr.dra.gov.pk/ctr?advance=true) registries each have a status for every one of the eight. Pakistan's regulator says it [adapted the US registry](https://www.dra.gov.pk/therapeutic-goods/clinical-trials-oversight/clinical-trials-registry/). [South Korea's](https://web.archive.org/web/20240713031335/https://cris.nih.go.kr/cris/resources/file/explain_en.pdf) has seven of the eight with nearly the same definitions, and leaves out invitation. [Australia and New Zealand's](https://web.archive.org/web/20231118073237/https://www.anzctr.org.au/docs/ANZCTR%20Data%20field%20explanation.pdf?t=133) has the same seven, with "Stopped early" for Terminated. [Japan's largest registry](https://web.archive.org/web/20220118232026/https://center6.umin.ac.jp/cgi-open-bin/ctr_e/index.cgi?function=02) and the [Pan African](https://pactr.samrc.ac.za/Search_v2.aspx) one match seven as well.

**People who merge registries.** They have the same problem we do. [ECRIN's index](https://github.com/ecrin-github/mdr-backend) of European and other trials starts from this list and adds words of its own for records that don't fit. So do [GregoryAI](https://github.com/brunoamaral/gregory-ai/blob/main/docs/trials-field-normalization.md) and [ctreg](https://github.com/kimmingul/ctreg), two smaller open-source projects. We found none that chose the World Health Organization's list.

**The web.** [Schema.org](https://schema.org/MedicalStudyStatus), the vocabulary that search engines read from web pages, has the same eight and adds two about results. [Wikidata](https://www.wikidata.org/wiki/Property:P8005) has them too, and names ClinicalTrials.gov as the source.

ClinicalTrials.gov itself holds about 615,000 trials. The next largest registry, [China's](https://web.archive.org/web/20261024092900/https://www.chictr.org.cn/recruitmentstatusprojEN.html), held about 133,000 in October 2026.

## Why not the World Health Organization's list

The [WHO's list](https://www.who.int/tools/clinical-trials-registry-platform/network/who-data-set) is the one serious rival. It is part of the data set that the WHO asks every registry to collect, and it has five values: Pending, Recruiting, Suspended, Complete and Other. Registries in [Iran](https://irct.ir/search/advanced), [Indonesia](https://ina-crr.kemkes.go.id/en/studi), [Cuba](https://web.archive.org/web/20251209172715/https://rpcec.sld.cu/en/by-recruitment) and [Lebanon](https://lbctr.moph.gov.lb/Files/User%20Guide.pdf) follow it closely.

Its trouble is "Complete". The WHO defines it as no longer recruiting, which is a different thing from finished. Here is what it does to three trials of Alzheimer's drugs:

| Trial | ClinicalTrials.gov's list | The WHO's list |
|---|---|---|
| [Aducanumab](https://clinicaltrials.gov/study/NCT02477800), stopped early in 2019 | Terminated | Complete |
| [Donanemab](https://clinicaltrials.gov/study/NCT05108922), ran to its end in 2023 | Completed | Complete |
| [Lecanemab](https://clinicaltrials.gov/study/NCT03887455), still following patients | Active, not recruiting | Complete |

About 395,000 trials on ClinicalTrials.gov would collapse into that one word. Somebody who filters for completed trials would also get trials that were stopped early and trials that are still treating people.

The WHO's own [search portal](https://trialsearch.who.int/AdvSearch.aspx) doesn't show its five values either. The trial records we looked at there say "Recruiting" or "Not Recruiting".

The WHO's list is better in one way. When a registry says only that recruiting is over, "Complete" fits and none of the eight does. We come back to that below.

The two lists don't conflict. The US rule's authors wrote that their definition is [consistent with the WHO's item](https://www.govinfo.gov/content/pkg/FR-2016-09-21/html/2016-22129.htm), and every one of the eight except Withdrawn fits inside one of the WHO's. Our crosswalk says which, so anyone who needs the WHO's words can work them out from ours. Nobody can go the other way.

## Why not the others

**HL7's FHIR**, the standard for exchanging health records, has [17 values](https://hl7.org/fhir/R5/codesystem-research-study-status.html) in its current version. It fits the registries' words as well as ClinicalTrials.gov's list does, because that version took in ClinicalTrials.gov's words. But it kept its older ones too. It now has both "Active" and "Recruiting" for a trial that is open to patients, and both "Administratively Completed" and "Terminated" for one that stopped early. A list that people filter by needs one word for each thing. France's registry is the only one we found that [publishes FHIR statuses](https://eclaire-api.sante.gouv.fr/R4/ResearchStudy/2017-A01490-53), in the older version.

**The European Union's registry**, CTIS, has [12 values](https://www.ema.europa.eu/en/documents/other/clinical-trial-information-system-ctis-public-portal-summary_en.pdf) that mix permission with progress. It separates "Authorised, recruiting" from "Ongoing, recruiting" by whether the first patient has joined. Few other registries tell us that, so we couldn't fill it.

**The NCI Thesaurus**, kept by the US National Cancer Institute, has terms for [most of these statuses](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C70756), but we found no closed list of them to adopt. Our crosswalk links to its terms.

**A list of our own** could fix the gaps below. It would also be one more list for everyone else to map to, and we would have to maintain it.

## How well each list fits

We gave every list the same test. We wrote each registry's words as the set of situations a trial can be in when the registry uses that word: not started, recruiting, closed but still treating people, finished, stopped early, and so on, 18 in all. A list can say a word if the whole set falls inside one of the list's values. It keeps the word's meaning if the two sets match, or differ only in whether invited participants are counted apart.

The first table covers the seven registries other than ClinicalTrials.gov that OpenAlex loads first: those of Britain, Germany, France, Switzerland, Argentina, Canada and Taiwan. It counts the 70,665 records there whose status word means something.

| List | Can say the word | Keeps its meaning |
|---|---:|---:|
| ClinicalTrials.gov, 8 values | 71% | 71% |
| WHO, 5 values | 72% | 10% |
| FHIR, current version, 17 values | 71% | 71% |
| CTIS, 12 values | 56% | 4% |

The second covers every registry that publishes a count for each status, ClinicalTrials.gov left out: about 317,000 records.

| List | Can say the word | Keeps its meaning |
|---|---:|---:|
| ClinicalTrials.gov, 8 values | 75% | 73% |
| WHO, 5 values | 87% | 51% |
| FHIR, current version, 17 values | 75% | 73% |
| CTIS, 12 values | 35% | 12% |

So the WHO's list covers more records, and it does that by merging things that people want apart. FHIR's ties with ClinicalTrials.gov's. What decided it for us was one word per meaning, and the number of people who already use the list.

This test has limits. The sets are our own reading of each registry's definitions, and some registries publish no definitions. We found no count for each status for India's, Iran's or Japan's largest registry, so they don't weigh in the second table. EudraCT, the EU's older register, counts a trial once for each status its countries give it. The numbers for each registry are in [fit.csv](../benchmarks/data/trial-statuses/fit.csv), the number of each list's values that each registry has is in [adoption.csv](../benchmarks/data/trial-statuses/adoption.csv), and our reading of each word is in the [crosswalk](../crosswalks/trial-statuses.csv).

## What the list can't say

**"Recruiting is over, and that's all we know."** A Swiss study of [caffeine and teenagers' sleep](https://www.humanforschung-schweiz.ch/en/trial-search/study-detail/58864) says only "recruitment completed". It may be finished, or it may still be following its teenagers. None of the eight says that, so we leave the status empty and show the registry's own words. This is rare in the registries we load first, about 240 Swiss records. It would matter more for the [Dutch registry](https://onderzoekmetmensen.nl/en/search), where about 16,000 records say it, or for Iran's.

**"Nobody has checked lately."** ClinicalTrials.gov marks a trial [Unknown](https://clinicaltrials.gov/study-basics/glossary) when its end date has passed and nobody has confirmed its status for two years. That is about 99,000 trials, one in six. Nobody can pick Unknown on the form: the site works it out. So we don't treat it as a status. We leave `status` empty and keep the last one stated in `last_known_status`.

We could have added statuses of our own for these two cases. Then it would no longer be somebody else's list, and everyone who uses ClinicalTrials.gov's would have to learn where ours differs.

## How other registries' words fit

The [crosswalk](../crosswalks/trial-statuses.csv) covers every list we read. It goes by what each registry means, because the same word can mean different things. "Complete" means recruiting is over in [Indonesia](https://ina-crr.kemkes.go.id/en/studi), and that the whole study is over in [Japan's newer registry](https://www.mhlw.go.jp/content/10800000/000659474.pdf). India says "Completed" only [once the data are analyzed](https://ctri.nic.in/Clinicaltrials/CTRI_Dataset_and_Description.pdf).

| Registry | Its words | Ours |
|---|---|---|
| Britain (ISRCTN) | No longer recruiting | Active, not recruiting |
| Germany (DRKS) | Recruiting withdrawn (before recruiting started) | Withdrawn |
| France (ECLAIRE) | Terminée (Fin anticipée), as on [this breast tumor study](https://eclaire-api.sante.gouv.fr/R4/ResearchStudy/2017-A01490-53) | Terminated |
| Argentina (RENIS) | Activo no incorporando | Active, not recruiting |
| Switzerland (HumRes) | recruitment completed | left empty |

We follow four rules:

1. **If a word doesn't settle which status it is, we state none.** Britain's "Stopped" doesn't say whether anyone had joined. It becomes Terminated only when the record reports participants.
2. **The registry's own words are always kept,** in `raw_status` on each registration.
3. **A national registry speaks for its own country.** France's says what is happening in France. Its status stays on its own record inside the trial, and doesn't become the status of a trial that also runs elsewhere.
4. **Old statuses expire.** We apply ClinicalTrials.gov's two-year rule to every registry. An open status on a trial whose end date has passed, with no update for two years, is left empty.

Each outside term is marked by how it compares with ours, using the words of the [SKOS](https://www.w3.org/TR/skos-reference/#mapping) standard: exact, close, narrow (theirs is narrower), broad (theirs is wider) or related (they overlap). The crosswalk to other lists is also in the API, in each status's `standard_terms`.

## Does it work on real trials?

About 1,200 trials that the British registry calls Completed are also on ClinicalTrials.gov with a current status. Nine in ten are Completed there too ([the counts](../benchmarks/data/trial-statuses/agreement.csv)). Most of the rest were stopped early or are still following patients. The British registry marks a trial Completed once its planned end date passes, unless an editor has recorded otherwise.

For about 2,300 of its 25,000 completed trials, the record was last edited before an end date that is now more than two years past. Nobody ever confirmed those endings, so we leave their status empty.

Some matches are weaker. The French registry's plain "Terminée" (ended) becomes Completed, because the registry has a separate word for an early end. In a sample of about 100 French records that are also on ClinicalTrials.gov, about 84% were Completed there and 12% were Terminated. China's main registry has no word for an early end, so we would leave its "Completed" empty.

## If the list changes

We compare our list with [ClinicalTrials.gov's machine-readable one](https://clinicaltrials.gov/api/v2/studies/enums) every night, and look for registry words that we haven't placed yet. If the National Library of Medicine adds a status, we will add it. If it drops one, our ID will stay and be marked as retired, so that nobody's link breaks.

If you think we have read a registry's word wrongly, open an issue in this repository and name the registry and the word.
