# Crosswalks

How the words of trial registries and of other standards map to the two lists OpenAlex uses. The reasons are in [trial statuses](../docs/trial-statuses.md) and [treatment types](../docs/intervention-types.md). The CSV and JSON files hold the same mappings; the JSON also has each value's definition and its matches in other standards.

**How to read `match`.** It starts from our value and says how the outside word compares with it, in the words of the [SKOS](https://www.w3.org/TR/skos-reference/#mapping) standard. So `narrow` means that theirs is the narrower one:

| `match` | Meaning | Example |
|---|---|---|
| `exact` | The same meaning | Japan's UMIN "No longer recruiting" and our Active, not recruiting |
| `close` | Nearly the same | ISRCTN "No longer recruiting" and our Active, not recruiting |
| `narrow` | Theirs is narrower than ours | The EU's "Authorised, recruitment pending" and our Not yet recruiting |
| `broad` | Theirs is wider than ours | The WHO's "Complete" and our Completed |
| `related` | The two overlap | |
| `none` or empty | Nothing on our list fits, or the word doesn't settle it | |

## trial-statuses.csv

One row for each word of each registry.

| Column | What it holds |
|---|---|
| `registry`, `registry_name` | Our short name for the registry, and its full name |
| `loaded_first` | `yes` for the registries OpenAlex loads first |
| `their_word` | The registry's word, as it prints it |
| `status` | The status a trial gets from this word. Empty when the word doesn't settle which |
| `match` | See above |
| `could_be` | Where `status` is empty or uncertain, the statuses the word could stand for |
| `records` | How many of the registry's records had this word when we counted in December 2026. Empty when the registry gives no count |
| `trial_states` | The situations a trial can be in when the registry uses this word, as codes from [states.csv](../benchmarks/data/trial-statuses/states.csv) |
| `note` | What the registry means by it, and any rule we apply |
| `url` | Where we read it |

For two registries, the word isn't enough. ISRCTN's "Stopped" becomes Terminated only when the record reports participants. Argentina's file has no update dates, so we use its open statuses only for trials that began in the last five years, and we don't use its "Activo incorporando pacientes" (active and recruiting) for observational studies or ones its health ministry funds. These rules are under `rules` in the JSON.

## intervention-types.csv

One row for each word of each registry (`kind` = `registry`) and of each standard (`kind` = `standard`).

| Column | What it holds |
|---|---|
| `kind`, `list` | Registry or standard, and its name |
| `loaded_first` | `yes` for the registries OpenAlex loads first |
| `their_word`, `english`, `their_code` | The word, our English for it where it needs one, and its code where the standard has one |
| `nearest` | Our closest type |
| `match` | See above |
| `type` | Registries only: the type a treatment gets from this word. Empty when the word doesn't settle it, even if one of ours is near. For a standard's terms, use `nearest` and `match` |
| `note`, `url` | What the word covers, and where we read it |

A registry with one row and no word gives its treatments no type.

## Two lists we left out

We also compared the treatment types with the Research Activity Codes of the UK's Health Research Classification System and with Cochrane's classification. Their terms don't allow them in an open file like this one, so the comparison is described in the [document](../docs/intervention-types.md) and not copied here.
