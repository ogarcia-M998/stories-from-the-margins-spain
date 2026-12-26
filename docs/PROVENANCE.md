# Where the data comes from: release 6.0.47

*Made by `python3 tools/provenance.py`, which counts the public database and nothing else. Do not edit by hand. The same figures are in `releases/<release>/provenance.json`. [En español](PROVENANCE.es.md).*

**In short.** AI models read the documents, entered them and summarised them, under human direction. **No person has compared this data with the documents as a whole.** Of the 75,037 statements entered from a reading, 61% were read on an image of the document. Of all 97,107 statements, 26,632 are linked to words copied from a source, and for 12,953 it has been judged that those words support them. For the rest you have the shelfmark, the page or image, and usually a link.

To follow one statement: `python3 tools/find.py show H-…` gives its source, its page, the words copied, who speaks and what was corrected.

## Who made each statement

| Statements | How many |
|---|---|
| all | 97,107 |
| entered from a reading | 75,037 |
| worked out by the program from other fields | 21,765 |
| from a decision, with its reason | 305 |

## How it was read

Only statements entered from a reading. "Read on an image" means that a model looked at the picture of the page. It does not mean that a person checked it.

| Code in `method` | Meaning | Statements | Share |
|---|---|---|---|
| `image` | Read on an image of the document | 38,863 | 52% |
| `ocr` | Read in text made by a machine (OCR) from print | 18,463 | 25% |
| `blind_rereading` | Read twice on the image, the second time without seeing the first, as the report says | 6,935 | 9% |
| `study` | Only a modern study or edition | 6,237 | 8% |
| `catalogue` | Only the archive's own description | 3,437 | 5% |
| `index` | Only an index | 1,052 | 1% |
| `search` | Only the results of a search | 43 | under 1% |
| `htr` | Read in text made by a machine from handwriting | 7 | under 1% |

## What supports it

| Code in `evidence` | Meaning | Statements | Share |
|---|---|---|---|
| `no_transcription_yet` | No transcription yet: only the page or image | 43,824 | 58% |
| `transcribed` | The words that support it are here and support it | 12,953 | 17% |
| `passage_not_judged` | Words of the document are linked, but nobody has judged whether they support it | 11,372 | 15% |
| `inferred` | Our deduction, marked as such | 2,672 | 4% |
| `quote_unverified` | A quotation was given, and no report at hand shows it word for word | 2,228 | 3% |
| `described` | Words of a cataloguer, an index or a study, not of the document | 1,988 | 3% |

3,004 quotations are listed in `unverified_quotes`, each with the reason.

### Both together

| Read | `no_transcription_yet` | `transcribed` | `passage_not_judged` | `inferred` | `quote_unverified` | `described` |
|---|---|---|---|---|---|---|
| `image` | 19,237 | 8,673 | 8,438 | 1,360 | 1,112 | 43 |
| `ocr` | 13,775 | 2,538 | 1,629 | 375 | 26 | 120 |
| `blind_rereading` | 3,754 | 1,388 | 695 | 210 | 887 | 1 |
| `study` | 3,461 | 337 | 473 | 380 | 45 | 1,541 |
| `catalogue` | 2,839 | 15 | 73 | 126 | 156 | 228 |
| `index` | 710 | 2 | 63 | 220 | 2 | 55 |
| `search` | 41 | 0 | 1 | 1 | 0 | 0 |
| `htr` | 7 | 0 | 0 | 0 | 0 | 0 |

## Who says it

| Speaker | Statements |
|---|---|
| named or given by kind | 33,548 |
| nobody wrote down who says it | 41,489 |

## From which archives

Grouped by the first words of the shelfmark, by this program. The database has no field yet for the archive that holds each document, so small archives are in the last row. More papers from one archive mean that we read more there, and not that more happened there.

| Archive or series | Sources | Statements | Of them, read on image |
|---|---|---|---|
| Gaceta de Madrid (BOE, historical collection) | 1,327 | 17,831 | 8% |
| Everything else: books, articles, press and other archives | 582 | 9,622 | 14% |
| Archivo General de Simancas | 399 | 5,277 | 98% |
| Archivo Histórico Nacional | 369 | 13,540 | 96% |
| Real Chancillería de Valladolid | 277 | 7,309 | 78% |
| Archivo de la Corona de Aragón | 254 | 14,468 | 99% |
| Archivo General de Indias | 149 | 3,149 | 96% |
| Archivo General de Navarra | 139 | 625 | 0% |
| Archivo Histórico Diocesano de San Sebastián, and the parish index of Euskadi | 81 | 651 | 0% |
| Archives départementales, France | 54 | 587 | 84% |
| Diocesan archive of Palencia | 43 | 275 | 0% |
| Boletines Oficiales de provincia | 35 | 324 | 56% |
| Provincial historical archives | 32 | 183 | 25% |
| Archivo Histórico de la Nobleza | 25 | 977 | 98% |
| Municipal archive of Errenteria | 23 | 219 | 97% |

## Kinds of source

| Kind | Sources |
|---|---|
| `gazette` | 1,352 |
| `case_file` | 992 |
| `register` | 434 |
| `royal_order` | 255 |
| `article` | 155 |
| `parish_entry` | 138 |
| `book` | 122 |
| `letter` | 107 |
| `press` | 86 |
| `catalogue` | 42 |
| `not_stated` | 36 |
| `early_print` | 31 |
| `other` | 20 |
| `database` | 15 |
| `own_report` | 4 |

3,179 of 3,789 have a link. 610 have only their reference. 218 documents are known only through somebody who cites them (`primary_sources`).

## Words copied from documents

| Whose words | Taken from | Passages |
|---|---|---|
| `document` | `image` | 7,868 |
| `document` | `ocr` | 2,065 |
| `unclear` | `edition_or_study` | 476 |
| `unclear` | `ocr` | 163 |
| `archive_staff` | `catalogue` | 147 |
| `document` | `edition_or_study` | 44 |
| `archive_staff` | `index` | 41 |
| `unclear` | `image` | 23 |
| `archive_staff` | `search_result` | 2 |

The words of a modern edition or study belong to somebody else: only the reference is here (`text_state`).

## People, by their best source

| Code in `persons.verification` | People |
|---|---|
| `image` | 8,972 |
| `htr_ocr` | 3,073 |
| `indirect` | 2,878 |
| `reread` | 57 |

## What has been checked, and by whom

- **By a person:** 15 readings of arguments were accepted by the owner of the project (`argument_readings.checked_by`). Nothing else records a check by a person.
- **Two readings of one passage, compared:** 23. They agree in 15 and differ in 8. The difference is written in `passage_checks`. It is too few to give a rate of error.
- **Statements against our own reading reports, by an AI model, on 23 December 2026:** 257 taken at random, with 6 errors (2%) and 19 inaccuracies (7%), all corrected. It compares with the report, not with the manuscript, and it was done on the first version. What was added later has not had such a check.
- **Two AI coders with the same documents and the same guide, on 24 December 2026:** they agreed on 26% to 68% of the codes, depending on the field. The guide was mended afterwards. The agreement has not been measured again.
- **Places:** 139 of 2,198 are marked as compared with a gazetteer. The rest have coordinates from the memory of an AI model.

## Corrections

2,868 corrections are kept in the table `corrections`, with the value before, the value after and the reason.

| Cause | Corrections |
|---|---|
| `omitted_context` | 2,329 |
| `misreading` | 181 |
| `wrong_inference` | 150 |
| `entry` | 126 |
| `catalogue` | 38 |
| `already_published` | 27 |
| `identity` | 17 |

| Standing of statements (`status`) | Statements |
|---|---|
| `current` | 95,151 |
| `provisional` | 1,645 |
| `disputed` | 173 |
| `corrected` | 91 |
| `refuted` | 33 |
| `overruled` | 12 |
| `superseded` | 2 |

## What this report cannot say

- **What we did not read.** `searches` has 22 searches, and only 1 say how many units were read. No count here shows how common anything was.
- **How many errors there are.** Nobody has measured it against the documents. `docs/BLANK_SPACES.md` says what is missing and why.
- **Which exact model read each early batch.** See `docs/AI_METHOD.md`.
