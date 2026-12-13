# Treatment types: why OpenAlex uses ClinicalTrials.gov's list

Every treatment in a clinical trial can carry a type, such as Drug or Device. Registries call these intervention types. In OpenAlex the types are the 11 values of ClinicalTrials.gov's [Intervention Type](https://clinicaltrials.gov/policy/protocol-definitions), exactly as the US National Library of Medicine defines them. This page explains how we chose that list, what we considered instead, and what the list does badly.

The survey behind it was done in December 2026. Counts are from that month unless we say otherwise.

## What a treatment type is

A trial tests one or more treatments. The [Diabetes Prevention Program](https://clinicaltrials.gov/study/NCT00004992) compared a lifestyle program, a pill and a placebo. Its ClinicalTrials.gov record lists all three and gives each a type:

| Treatment | Type |
|---|---|
| Intensive lifestyle | Behavioral |
| Metformin | Drug |
| Placebo | Drug |

Types let you find trials of surgery, or compare how many trials test drugs and how many test behavior.

## What we wanted from a list

1. **Somebody else maintains it.** A public vocabulary is hard to change once people build on it, so we'd rather follow a standard than invent one.
2. **Registries already use it.** OpenAlex reports what a registry says about a trial. If no registry uses a list, every type on it would have to be guessed.
3. **It can hold what registries print.** A list that leaves many treatments with no type isn't much use.
4. **We may share it.** OpenAlex data is [CC0](https://creativecommons.org/publicdomain/zero/1.0/), so the list must be free to copy.

## Why ClinicalTrials.gov's list

**The registries that use it hold the most records.** ClinicalTrials.gov alone holds about 615,000. That is nearly half of all the registrations we could count, across more than 40 registries.

**Other countries have copied it.** [Malaysia's registry](https://nmrr.gov.my/documents) uses all 11 types with the same definitions, and adds two for surveys. The registries of [Britain](https://www.isrctn.com/page/definitions), [Brazil](https://ensaiosclinicos.gov.br/pop_rebec.pdf), [South Korea](https://web.archive.org/web/20240713031335/https://cris.nih.go.kr/cris/resources/file/explain_en.pdf), [Argentina](https://datos.salud.gob.ar/dataset/registro-nacional-de-investigaciones-en-salud-renis), [Thailand](https://web.archive.org/web/20230321103028/https://www.thaiclinicaltrials.org/public/pages/search.php) and [Cuba](https://web.archive.org/web/20260117033641/https://rpcec.sld.cu/tipo_intervencion) use a shorter or slightly changed version.

| Whose list | Who uses it | Registrations |
|---|---|---|
| ClinicalTrials.gov's, as is or lightly changed | US, Malaysia, Britain, Brazil, Argentina, South Korea, Thailand, Cuba | about 700,000 |
| Australia's | Australia and New Zealand, Iran, South Africa, the Pan African registry | about 86,000 |
| One of their own | India, Japan (two), China's drug regulator, the Netherlands, Israel, Peru, Lebanon and others | about 280,000 |
| No list of types | China's main registry, the EU (two), Germany, France, Switzerland, Canada, Spain, Taiwan and others | about 290,000 |

These are all of each registry's registrations, including those that state no type. A trial in two registries counts twice. Malaysia's 40,000 includes other medical research. We found no current size for South Korea or Thailand, so the totals leave them out.

**It is stable.** It had [6 types in 2001](https://web.archive.org/web/20011103064329/http://prsinfo.clinicaltrials.gov/definitions.html), [9 by 2007](https://web.archive.org/web/20071218112052/http://prsinfo.clinicaltrials.gov/definitions.html) and [11 since January 2017](https://web.archive.org/web/20170228030819/https://prsinfo.clinicaltrials.gov/definitions.html).

**The field is required by law.** US rules require many trials of drugs and devices to [state an intervention type](https://www.ecfr.gov/current/title-42/part-11) when they register. The rules don't fix the 11 values themselves.

**It is free to copy.** The list and its definitions are the work of a US government agency, so they have no copyright in the US.

## What we considered instead

### ICH M11, the new international standard

In November 2025 the drug regulators of the US, Europe, Japan and other countries adopted [ICH M11](https://www.ema.europa.eu/en/documents/regulatory-procedural-guideline/ich-m11-clinical-electronic-structured-harmonised-protocol-cesharp-technical-specification-step-5_en.pdf), a template for trial protocols. It has [its own list of 12 types](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C217284), and it came closest to what we wanted.

It's close to ClinicalTrials.gov's list, with three main changes: it separates vaccines from other biological products, it separates surgery from other procedures, and it has no Other.

Those separations are useful, but the type on an existing record can't fill them. When a record says "Biological/Vaccine", it doesn't say which of the two it is. And a treatment such as usual care, the comparison in [this trial](https://clinicaltrials.gov/study/NCT05026775), has no place in the list.

We tested it on the 469,999 interventional trials on ClinicalTrials.gov, using only the type each record states. A quarter of them would have no type at all, because everything they test is typed Other, Biological/Vaccine, Procedure/Surgery or Genetic. (Genetic is on that list because ICH M11 means only gene therapy by it, while ClinicalTrials.gov adds stem cells and recombinant DNA.) If we added Other ourselves, 11% would still have none, and the list would no longer be the standard. A model that reads treatment names could place many of these, but the type would then be our guess and not the registry's. You can redo the test from [the counts](../benchmarks/data/intervention-types/ctgov-type-sets.tsv) and [how we matched the types](../benchmarks/data/intervention-types/ctgov-to-ich-m11.tsv).

Going the other way loses less. By its definition, each of the 12 matches one of ClinicalTrials.gov's 11 or is a narrower version of it. So a registry that moves to ICH M11 will still fit OpenAlex. We found no registry that uses it yet.

### CDISC's Intervention Type

[CDISC](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C99078) sets the formats drug companies use to send trial data to regulators. Its 13 values are also a finer version of ClinicalTrials.gov's list, with no Other, so it has the same problem as ICH M11. [One of Japan's registries](https://web.archive.org/web/20220118232026/https://center6.umin.ac.jp/cgi-open-bin/ctr_e/index.cgi?function=02) has eight types of its own and matches them to CDISC's.

### The Australian registry's list

[Australia and New Zealand's registry](https://web.archive.org/web/20231118073237/https://www.anzctr.org.au/docs/ANZCTR%20Data%20field%20explanation.pdf?t=133) has 12 values, and the registries of [Iran](https://irct.ir/search/advanced), [South Africa](https://sanctr.samrc.ac.za/Search_v2.aspx) and [the Pan African registry](https://pactr.samrc.ac.za/Search_v2.aspx) use similar ones. They mix what a treatment is with what it's for: "Treatment: drugs" sits beside "Prevention" and "Rehabilitation". A trial marked Prevention could be testing a vaccine, a diet or a device.

### HRCS and Cochrane

British health funders sort research grants with the [Health Research Classification System](https://hrcsonline.net/research-activities/6-evaluation-of-treatments-and-therapeutic-interventions/) (HRCS). [Cochrane](https://web.archive.org/web/20250216114929/https://linkeddata.cochrane.org/interventions-and-comparisons) sorts its reviews with a list of 15 that [was built from it](https://pmc.ncbi.nlm.nih.gov/articles/PMC3247075/).

Both make distinctions that ClinicalTrials.gov's list doesn't. They have a place for physiotherapy, and Cochrane's has one for education. But no registry uses them, so a model would have to guess the type of every treatment. HRCS's [terms](https://hrcsonline.net/getting-started/purpose-of-the-hrcs/conditions-of-use/) also rule out changing it or using it commercially, which CC0 data can't promise.

### WHO, MeSH, SNOMED CT and others

- The World Health Organization's [standard data set](https://www.who.int/tools/clinical-trials-registry-platform/network/who-data-set) asks registries to describe treatments in free text. It has no list of types.
- WHO's [classification of health interventions](https://www.who.int/standards/classifications/international-classification-of-health-interventions) describes acts, such as a specific operation, in fine detail. It isn't a short list of kinds.
- [MeSH](https://id.nlm.nih.gov/mesh/D013812) and SNOMED CT name thousands of specific treatments, with no short list of kinds either.
- [schema.org's MedicalTrial](https://schema.org/MedicalTrial) defines no treatment types.

### A list of our own

We could have added types such as Exercise or Vaccine. But the registries we load don't say which treatments belong there. The list would look better and the data would not.

## What the list does badly

**Other is large.** It holds 18% of the treatments on ClinicalTrials.gov. We read a random 100 of them. About a fifth were placebos, usual care and other comparisons, and another fifth were exercise and physiotherapy, which have no type of their own.

**People choose differently for the same thing.** Of the treatments named just "exercise", about 1,000 are typed Other and about 750 Behavioral. Antibody drugs are typed Drug about four times out of five, and mostly Biological/Vaccine otherwise.

**Many Genetic entries are laboratory tests.** The definition covers gene transfer, stem cells and recombinant DNA. We read 47 treatments typed Genetic, picked at random, and about two in three were laboratory tests. [This cancer trial](https://clinicaltrials.gov/study/NCT00567229) lists microarray analysis as Genetic.

**Vaccines can't be picked out alone.** They share a type with antibodies and blood products.

OpenAlex shows the type the registry reported, and doesn't correct it. If you need every trial of some kind of treatment, as for a systematic review, don't rely on the type alone. Search the treatment names too.

## How other registries' words are matched

Each type in the API has a `standard_terms` list: the nearest words in other registries and standards. `match` compares their word with ours, in the five senses [SKOS](https://www.w3.org/TR/skos-reference/#mapping) uses: exact, close, narrow (theirs is narrower), broad (theirs is wider) and related (the two overlap).

A nearest word isn't always good enough to give a treatment a type. We follow three rules:

1. An exact, close or narrow word gives the type. Argentina's "Medicamento" gives Drug.
2. A broad or related word gives no type. Argentina's "Terapia génica o celular" means gene or cell therapy, and doesn't say which. Australia's "Treatment: drugs" includes vaccines.
3. The exception is a registry's own "Other", which gives Other.

Rule 2 is costly for some registries we don't load yet, because "drug" on their lists also covers biological medicines. We'll settle those words before we load each registry.

Appendix 3 lists the words of the 47 registries we looked at. (Our list for trial statuses also has 47, but not quite the same ones: it adds two search portals that copy other registries, and leaves out Tanzania's registry and a closed Japanese one.) The same table is available [as a CSV file](../crosswalks/intervention-types.csv).

### When a registry gives one type to the whole trial

Britain's registry and Argentina's state one type for a whole trial, not one for each treatment. OpenAlex doesn't copy that type onto every treatment. Such a trial has a single treatment entry that holds the type, along with the names if the registry lists any. [This British trial](https://www.isrctn.com/ISRCTN10008907) of exercise has one entry, with no name, typed Behavioral.

If the trial is also on ClinicalTrials.gov, OpenAlex shows the treatments listed there. RECOVERY, the British COVID-19 trial, is Drug as a whole in [the British registry](https://www.isrctn.com/ISRCTN50189673). [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT04381936) lists about 20 treatments and types each one, so OpenAlex shows those: aspirin is a Drug, and convalescent plasma is Biological/Vaccine.

Thailand's registry gives a type to each arm of a trial. We don't load it yet, and we'll decide how to show those types when we do.

We checked how well the two levels agree on 1,791 trials that are in both the British registry and ClinicalTrials.gov. In 1,243 of them the British registry names a specific kind of treatment. In 1,056 of those (85%), at least one treatment on ClinicalTrials.gov has the same type. It varies by kind: 91% for drugs, 63% for procedures and 42% for supplements ([the counts](../benchmarks/data/intervention-types/isrctn-vs-ctgov-same-trial.tsv)).

## Which trials have no type

Five of the first eight registries in OpenAlex state no treatment types: those of France, Germany, Switzerland, Canada and Taiwan. They are 7% of the registrations we loaded, but 61% of the ones from outside ClinicalTrials.gov. If you filter by type, you'll miss the trials that are only in those registries. A trial that is also on ClinicalTrials.gov gets its types from there.

## If the list changes

If ClinicalTrials.gov adds a type, we plan to add it too, and to keep the existing IDs working. Think we got something wrong? Open an issue in this repository.

## Appendix 1. The 11 types

| ID | Name | Meaning |
|---|---|---|
| `drug` | Drug | A medicine or other chemical substance, including placebo. |
| `device` | Device | A medical device, including a sham device. |
| `biological` | Biological/Vaccine | A product made from living sources, such as a vaccine, an antibody or a blood product. |
| `procedure` | Procedure/Surgery | An operation or other medical procedure. |
| `radiation` | Radiation | Treatment with radiation, such as radiotherapy. |
| `behavioral` | Behavioral | An intervention that works through behavior, such as psychotherapy or lifestyle counseling. |
| `genetic` | Genetic | A genetic intervention, including gene transfer, stem cells and recombinant DNA. |
| `dietary-supplement` | Dietary Supplement | A supplement to the diet, such as vitamins or minerals. |
| `combination-product` | Combination Product | A product that combines two or more of: a drug, a device, a biological product. |
| `diagnostic-test` | Diagnostic Test | A test used to find or identify a condition, such as imaging or a laboratory test. |
| `other` | Other | A treatment the registry itself lists as Other, such as usual care, exercise or physiotherapy. A treatment with no stated type has no type, not Other. |

## Appendix 2. The standards' values

"Match" compares their value with ours: *narrow* means theirs is narrower.

### ICH M11 Intervention Type

| Their value | NCI Thesaurus code | Our nearest type | Match |
|---|---|---|---|
| Drug | [C1909](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C1909) | Drug | exact |
| Medical Device | [C16830](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C16830) | Device | exact |
| Biologic | [C307](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C307) | Biological/Vaccine | narrow |
| Vaccine | [C923](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C923) | Biological/Vaccine | narrow |
| Non-Surgical Procedure | [C218507](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C218507) | Procedure/Surgery | narrow |
| Surgery | [C15329](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C15329) | Procedure/Surgery | narrow |
| Radiation | [C15313](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C15313) | Radiation | exact |
| Behavioral | [C15184](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C15184) | Behavioral | exact |
| Genetic | [C15238](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C15238) | Genetic | narrow |
| Dietary Supplement | [C1505](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C1505) | Dietary Supplement | exact |
| Combination Product | [C54696](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C54696) | Combination Product | exact |
| Diagnostic | [C18020](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C18020) | Diagnostic Test | exact |

### CDISC SDTM Intervention Type

| Their value | NCI Thesaurus code | Our nearest type | Match |
|---|---|---|---|
| DRUG | [C1909](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C1909) | Drug | exact |
| DEVICE | [C16830](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C16830) | Device | exact |
| BIOLOGIC | [C307](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C307) | Biological/Vaccine | narrow |
| VACCINE | [C923](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C923) | Biological/Vaccine | narrow |
| PROCEDURE | [C98769](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C98769) | Procedure/Surgery | exact |
| NON-SURGICAL PROCEDURE | [C218507](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C218507) | Procedure/Surgery | narrow |
| SURGERY | [C15329](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C15329) | Procedure/Surgery | narrow |
| RADIATION | [C15313](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C15313) | Radiation | exact |
| BEHAVIORAL THERAPY | [C15184](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C15184) | Behavioral | exact |
| GENETIC | [C15238](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C15238) | Genetic | narrow |
| DIETARY SUPPLEMENT | [C1505](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C1505) | Dietary Supplement | exact |
| COMBINATION PRODUCT | [C54696](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C54696) | Combination Product | exact |
| DIAGNOSTIC TEST | [C18020](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C18020) | Diagnostic Test | exact |

## Appendix 3. Each registry's words

"Type given" is what a treatment with that word gets in OpenAlex. A blank nearest type means nothing on our list fits. Mappings for registries OpenAlex doesn't load yet are drafts.

### [ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies/enums)

Stated one for each treatment.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| DRUG | Drug | exact | Drug |
| DEVICE | Device | exact | Device |
| BIOLOGICAL | Biological/Vaccine | exact | Biological/Vaccine |
| PROCEDURE | Procedure/Surgery | exact | Procedure/Surgery |
| RADIATION | Radiation | exact | Radiation |
| BEHAVIORAL | Behavioral | exact | Behavioral |
| GENETIC | Genetic | exact | Genetic |
| DIETARY_SUPPLEMENT | Dietary Supplement | exact | Dietary Supplement |
| COMBINATION_PRODUCT | Combination Product | exact | Combination Product |
| DIAGNOSTIC_TEST | Diagnostic Test | exact | Diagnostic Test |
| OTHER | Other | exact | Other |

### [ISRCTN](https://www.isrctn.com/page/definitions)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Drug | Drug | exact | Drug |
| Device | Device | exact | Device |
| Biological/Vaccine | Biological/Vaccine | exact | Biological/Vaccine |
| Procedure/Surgery | Procedure/Surgery | exact | Procedure/Surgery |
| Behavioural | Behavioral | exact | Behavioral |
| Supplement | Dietary Supplement | exact | Dietary Supplement |
| Genetic | Genetic | close | Genetic |
| Other | Other | broad | Other |
| Mixed |  |  | none |
| Drug/Device |  |  | none |
| Not Specified |  |  | none |
| (blank) |  |  | none |

### [RENIS (Argentina)](https://datos.salud.gob.ar/)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Medicamento | Drug | exact | Drug |
| Biológico/Vacunas | Biological/Vaccine | exact | Biological/Vaccine |
| Dispositivo | Device | exact | Device |
| Comportamiento | Behavioral | exact | Behavioral |
| Procedimiento/Cirugía | Procedure/Surgery | exact | Procedure/Surgery |
| Suplemento dietario | Dietary Supplement | exact | Dietary Supplement |
| Radiación | Radiation | exact | Radiation |
| Diagnóstico | Diagnostic Test | exact | Diagnostic Test |
| Otro | Other | broad | Other |
| Terapia génica o celular | Genetic | related | none |
| (blank) |  |  | none |

### [ANZCTR (Australia and New Zealand)](https://www.anzctr.org.au/) (draft)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Treatment: drugs | Drug | broad | none |
| Treatment: surgery | Procedure/Surgery | narrow | Procedure/Surgery |
| Treatment: devices | Device | close | Device |
| Treatment: other | Other | related | Other |
| Behaviour | Behavioral | close | Behavioral |
| Lifestyle | Behavioral | close | Behavioral |
| Other interventions | Other | related | Other |
| Prevention |  |  | none |
| Rehabilitation |  |  | none |
| Diagnosis / prognosis | Diagnostic Test | related | none |
| Early detection / screening |  |  | none |
| Not applicable |  |  | none |

### [CRiS (South Korea)](https://cris.nih.go.kr/) (draft)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Drug | Drug | exact | Drug |
| Medical Device | Device | exact | Device |
| Biological/Vaccine | Biological/Vaccine | exact | Biological/Vaccine |
| Procedure/Surgery | Procedure/Surgery | exact | Procedure/Surgery |
| Radiation | Radiation | exact | Radiation |
| Behavioral | Behavioral | exact | Behavioral |
| Genetic | Genetic | exact | Genetic |
| Dietary Supplement | Dietary Supplement | exact | Dietary Supplement |
| Others | Other | broad | Other |
| 혼합 (mixed) |  |  | none |

### [CTRI (India)](https://ctri.nic.in/) (draft)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Drug | Drug | exact | Drug |
| Biological | Biological/Vaccine | narrow | Biological/Vaccine |
| Vaccine | Biological/Vaccine | narrow | Biological/Vaccine |
| Medical Device | Device | exact | Device |
| Surgical/Anesthesia | Procedure/Surgery | narrow | Procedure/Surgery |
| Radiation Therapy | Radiation | close | Radiation |
| Behavioral | Behavioral | exact | Behavioral |
| Nutraceutical | Dietary Supplement | close | Dietary Supplement |
| Probiotic | Dietary Supplement | related | none |
| Diagnostic | Diagnostic Test | close | Diagnostic Test |
| Stem Cell Therapy | Genetic | narrow | Genetic |
| Screening |  |  | none |
| Preventive |  |  | none |
| Dentistry |  |  | none |
| Process of Care Changes |  |  | none |
| Physiotherapy (Not Including YOGA) | Other | related | none |
| Yoga & Naturopathy |  |  | none |
| Ayurveda |  |  | none |
| Homeopathy |  |  | none |
| Siddha |  |  | none |
| Unani |  |  | none |
| Other (Specify) | Other | related | Other |

### [Chinese drug trial platform (CDE)](http://www.chinadrugtrials.org.cn/) (draft)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| 化学药物 (chemical drug) | Drug | narrow | Drug |
| 生物制品 (biological product) | Biological/Vaccine | close | Biological/Vaccine |
| 中药/天然药物 (traditional Chinese or natural medicine) | Drug | narrow | Drug |

### [EDA (Egypt)](https://edaegypt.gov.eg/) (draft)

Stated one for each treatment.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Pharmaceutical | Drug | close | Drug |
| Biological | Biological/Vaccine | close | Biological/Vaccine |
| medical device | Device | exact | Device |
| Herbal |  |  | none |
| Innovative |  |  | none |

### [IRCT (Iran)](https://irct.ir/) (draft)

Stated one for each treatment.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Treatment - Drugs | Drug | broad | none |
| Treatment - Devices | Device | close | Device |
| Treatment - Surgery | Procedure/Surgery | narrow | Procedure/Surgery |
| Treatment - Other | Other | related | Other |
| Placebo | Drug | related | none |
| Behavior | Behavioral | exact | Behavioral |
| Lifestyle | Behavioral | close | Behavioral |
| Diagnosis | Diagnostic Test | related | none |
| Other | Other | related | Other |
| Prevention |  |  | none |
| Rehabilitation |  |  | none |
| Early detection |  |  | none |
| N/A |  |  | none |

### [JMACCT-CTR (Japan, closed)](https://dbcentre3.jmacct.med.or.jp/) (draft)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| DRUG | Drug | close | Drug |

### [LBCTR (Lebanon)](https://lbctr.moph.gov.lb/) (draft)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| pharmacological | Drug | broad | none |
| surgical | Procedure/Surgery | narrow | Procedure/Surgery |
| behavioral treatment | Behavioral | exact | Behavioral |
| devices | Device | exact | Device |
| radiation | Radiation | exact | Radiation |
| genetic | Genetic | exact | Genetic |
| diagnostic | Diagnostic Test | close | Diagnostic Test |
| life style changes | Behavioral | close | Behavioral |
| educational programs |  |  | none |
| dietary intervention |  |  | none |
| quality improvement |  |  | none |
| process of care changes |  |  | none |
| preventive measures |  |  | none |
| complementary therapies |  |  | none |
| rehabilitation strategies |  |  | none |
| combination |  |  | none |

### [MyTrial (Israel)](https://my.health.gov.il/CliniTrials/) (draft)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Drug | Drug | broad | none |
| Medical Device | Device | exact | Device |
| Therapies (advanced therapies) |  |  | none |
| Genetic | Diagnostic Test | related | none |
| No product |  |  | none |

### [NMRR (Malaysia)](https://nmrr.gov.my/) (draft)

Stated one for each treatment.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Drug | Drug | exact | Drug |
| Device | Device | exact | Device |
| Biological/Vaccine | Biological/Vaccine | exact | Biological/Vaccine |
| Procedure/Surgery | Procedure/Surgery | exact | Procedure/Surgery |
| Radiation | Radiation | exact | Radiation |
| Behavioral | Behavioral | exact | Behavioral |
| Genetic | Genetic | exact | Genetic |
| Dietary Supplement | Dietary Supplement | exact | Dietary Supplement |
| Combination Product | Combination Product | exact | Combination Product |
| Diagnostic Test | Diagnostic Test | exact | Diagnostic Test |
| Others (to specify) | Other | close | Other |
| Questionnaire |  |  | none |
| Qualitative Method |  |  | none |

### [NPCTR (Nepal)](https://npctr.nhrc.gov.np/) (draft)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Drug | Drug | broad | none |
| Vaccine | Biological/Vaccine | narrow | Biological/Vaccine |
| Medical devices | Device | exact | Device |
| Surgical anesthesia | Procedure/Surgery | narrow | Procedure/Surgery |
| Radiation therapy | Radiation | close | Radiation |
| Behavioral | Behavioral | exact | Behavioral |
| Diagnostic | Diagnostic Test | close | Diagnostic Test |
| Stem cell therapy | Genetic | narrow | Genetic |
| Physiotherapy | Other | related | none |
| Others (Specify) | Other | related | Other |
| Preventive |  |  | none |
| Screening |  |  | none |
| Dentistry |  |  | none |
| Traditional/Complementary medicine |  |  | none |

### [OMON (Netherlands)](https://onderzoekmetmensen.nl/) (draft)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Medicine | Drug | broad | none |
| Medical device | Device | exact | Device |
| Surigical procedure [sic] | Procedure/Surgery | narrow | Procedure/Surgery |
| Psychosocial intervention | Behavioral | narrow | Behavioral |
| Life style intervention | Behavioral | close | Behavioral |
| In-vitro diagnostic | Diagnostic Test | narrow | Diagnostic Test |
| Intervention with ionizing radiation | Radiation | close | Radiation |
| Food (substances) | Dietary Supplement | related | none |
| Other intervention | Other | related | Other |
| Movement therapy |  |  | none |
| Cell therapy |  |  | none |
| Product containing living (micro-) organisms or viruses |  |  | none |
| Exposure research |  |  | none |
| No intervention |  |  | none |

### [PACTR (Africa)](https://pactr.samrc.ac.za/) (draft)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Treatment: Drugs | Drug | broad | none |
| Treatment: Devices | Device | close | Device |
| Treatment: Surgery | Procedure/Surgery | narrow | Procedure/Surgery |
| Treatment: Other | Other | related | Other |
| Prevention |  |  | none |
| Rehabilitation |  |  | none |
| Prevention: Vaccines | Biological/Vaccine | narrow | Biological/Vaccine |
| Diagnosis / Prognosis | Diagnostic Test | related | none |
| Early detection /Screening |  |  | none |
| Education /Training |  |  | none |
| Physical activity and nutrition |  |  | none |
| Psychosocial | Behavioral | narrow | Behavioral |
| Supportive care |  |  | none |
| Other Interventions | Other | related | Other |

### [REPEC (Peru)](https://ensayosclinicos-repec.ins.gob.pe/) (draft)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Producto farmacéutico | Drug | broad | none |
| Dispositivo médico | Device | exact | Device |
| Producto herbario |  |  | none |
| Producto galénico | Drug | narrow | Drug |
| Producto Complementario |  |  | none |
| Producto dietético y edulcorante | Dietary Supplement | related | none |
| Otro | Other | related | Other |

### [RPCEC (Cuba)](https://rpcec.sld.cu/) (draft)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Fármacos (incluyendo placebo) | Drug | exact | Drug |
| Equipos médicos (incluyendo las simulaciones) | Device | exact | Device |
| Biológicos-Vacunas | Biological/Vaccine | exact | Biological/Vaccine |
| Procedimientos-Quirúrgicos | Procedure/Surgery | exact | Procedure/Surgery |
| Radiación | Radiation | exact | Radiation |
| Conductual (psicoterapia, estilos de vida aconsejables) | Behavioral | exact | Behavioral |
| Genética (incluye transferencia de genes, células madres, y ADN recombinante) | Genetic | exact | Genetic |
| Suplementos nutricionales (vitaminas, minerales) | Dietary Supplement | exact | Dietary Supplement |
| Medicina natural y tradicional |  |  | none |
| Otros | Other | broad | Other |

### [ReBEC (Brazil)](https://ensaiosclinicos.gov.br/) (draft)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Drug | Drug | exact | Drug |
| Device | Device | exact | Device |
| Biological/vaccine | Biological/Vaccine | exact | Biological/Vaccine |
| Procedure/surgery | Procedure/Surgery | exact | Procedure/Surgery |
| Radiation | Radiation | exact | Radiation |
| Behavioural | Behavioral | exact | Behavioral |
| Genetics | Genetic | exact | Genetic |
| Dietary supplement | Dietary Supplement | exact | Dietary Supplement |
| Other | Other | broad | Other |

### [SANCTR (South Africa)](https://sanctr.samrc.ac.za/) (draft)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Treatment: Drugs | Drug | broad | none |
| Treatment: Devices | Device | close | Device |
| Treatment: Surgery | Procedure/Surgery | narrow | Procedure/Surgery |
| Treatment: Other | Other | related | Other |
| Prevention |  |  | none |
| Rehabilitation |  |  | none |
| Prevention: Vaccines | Biological/Vaccine | narrow | Biological/Vaccine |
| Diagnosis / Prognosis | Diagnostic Test | related | none |
| Early detection /Screening |  |  | none |
| Education /Training |  |  | none |
| Physical activity and nutrition |  |  | none |
| Psychosocial | Behavioral | narrow | Behavioral |
| Supportive care |  |  | none |
| Other Interventions | Other | related | Other |

### [TCTR (Thailand)](https://www.thaiclinicaltrials.org/) (draft)

Stated one for each study arm.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Drug | Drug | exact | Drug |
| Device | Device | exact | Device |
| Biological/Vaccine | Biological/Vaccine | exact | Biological/Vaccine |
| Procedure/Surgery | Procedure/Surgery | exact | Procedure/Surgery |
| Radiation | Radiation | exact | Radiation |
| Behavioral | Behavioral | exact | Behavioral |
| Genetic | Genetic | exact | Genetic |
| Dietary Supplement | Dietary Supplement | exact | Dietary Supplement |
| No treatment |  |  | none |
| Other | Other | broad | Other |

### [UMIN-CTR (Japan)](https://www.umin.ac.jp/ctr/) (draft)

Stated for the whole trial.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| Medicine | Drug | broad | none |
| Vaccine | Biological/Vaccine | narrow | Biological/Vaccine |
| Gene | Genetic | narrow | Genetic |
| Food | Dietary Supplement | related | none |
| Device / equipment | Device | exact | Device |
| Behavior / custom | Behavioral | close | Behavioral |
| Maneuver | Procedure/Surgery | broad | none |
| Other | Other | related | Other |

### [jRCT (Japan)](https://jrct.mhlw.go.jp/) (draft)

Stated one for each treatment.

| Their word | Our nearest type | Match | Type given |
|---|---|---|---|
| 医薬品 (medicines) | Drug | broad | none |
| 医療機器 (medical devices) | Device | exact | Device |
| 再生医療等製品 (regenerative medicine products) | Biological/Vaccine | related | none |

### Registries that state no treatment type

[DRKS (Germany)](https://drks.de/), [ECLAIRE (France)](https://eclaire-api.sante.gouv.fr/R4/ResearchStudy), [Health Canada](https://health-products.canada.ca/ctdb-bdec/), [HumRes (Switzerland)](https://www.humanforschung-schweiz.ch/), [Taiwan FDA](https://data.gov.tw/dataset/177198), [CTIS (EU)](https://euclinicaltrials.eu/), [ChiCTR (China)](https://www.chictr.org.cn/), [DRAP (Pakistan)](https://www.dra.gov.pk/), [EU Clinical Trials Register](https://www.clinicaltrialsregister.eu/), [HMA-EMA catalogue](https://catalogues.ema.europa.eu/), [HSA (Singapore)](https://www.hsa.gov.sg/), [INA-CRR (Indonesia)](https://ina-crr.kemkes.go.id/), [INVIMA (Colombia)](https://www.invima.gov.co/), [ITMCTR (China)](http://itmctr.ccebtcm.org.cn/), [JapicCTI (Japan, closed)](https://www.clinicaltrials.jp/), [Netherlands Trial Register (closed 2022, now in OMON)](http://web.archive.org/web/20211027084455/https://www.trialregister.nl/), [Nigeria Clinical Trials Registry](https://web.archive.org/web/20161122180608/http://nctr.nhrec.net/1Trial_Reg.php), [PHRR (Philippines)](https://registry.healthresearch.ph/), [Pharmacy and Poisons Board (Kenya)](https://ctr.pharmacyboardkenya.org/), [REec (Spain)](https://reec.aemps.es/), [Russia's register of authorised clinical trials](https://rulaws.ru/acts/Prikaz-Minzdrava-Rossii-ot-23.12.2024-N-708n/), [SCTR (Saudi Arabia)](https://sctr.sfda.gov.sa/), [SLCTR (Sri Lanka)](https://slctr.lk/), [TzCTR (Tanzania)](https://imis2.tmda.go.tz/).
