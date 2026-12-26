# Where the data comes from: release 6.0.50

*Made by `python3 tools/provenance.py`, which counts the public database and nothing else. Do not edit by hand. The same figures are in `releases/<release>/provenance.json`. [En español](PROVENANCE.es.md).*

**In short.** AI models read the documents, entered them and summarised them, under human direction. **No person has compared this data with the documents as a whole.** Of the 81,477 statements entered from a reading, 59% were read on an image of the document. Of all 105,202 statements, 34,355 are linked to words copied from a source, and for 17,303 it has been judged that those words support them. For the rest you have the shelfmark, the page or image, and usually a link.

To follow one statement: `python3 tools/find.py show H-…` gives its source, its page, the words copied, who speaks and what was corrected.

## Who made each statement

| Statements | How many |
|---|---|
| all | 105,202 |
| entered from a reading | 81,477 |
| worked out by the program from other fields | 23,420 |
| from a decision, with its reason | 305 |

## How it was read

Only statements entered from a reading. "Read on an image" means that a model looked at the picture of the page. It does not mean that a person checked it.

| Code in `method` | Meaning | Statements | Share |
|---|---|---|---|
| `image` | Read on an image of the document | 40,878 | 50% |
| `ocr` | Read in text made by a machine (OCR) from print | 19,266 | 24% |
| `study` | Only a modern study or edition | 9,649 | 12% |
| `blind_rereading` | Read twice on the image, the second time without seeing the first, as the report says | 6,935 | 9% |
| `catalogue` | Only the archive's own description | 3,647 | 4% |
| `index` | Only an index | 1,052 | 1% |
| `search` | Only the results of a search | 43 | under 1% |
| `htr` | Read in text made by a machine from handwriting | 7 | under 1% |

## What supports it

| Code in `evidence` | Meaning | Statements | Share |
|---|---|---|---|
| `no_transcription_yet` | No transcription yet: only the page or image | 42,511 | 52% |
| `transcribed` | The words that support it are here and support it | 17,303 | 21% |
| `passage_not_judged` | Words of the document are linked, but nobody has judged whether they support it | 11,147 | 14% |
| `described` | Words of a cataloguer, an index or a study, not of the document | 5,411 | 7% |
| `inferred` | Our deduction, marked as such | 2,898 | 4% |
| `quote_unverified` | A quotation was given, and no report at hand shows it word for word | 2,207 | 3% |

3,073 quotations are listed in `unverified_quotes`, each with the reason.

### Both together

| Read | `no_transcription_yet` | `transcribed` | `passage_not_judged` | `described` | `inferred` | `quote_unverified` |
|---|---|---|---|---|---|---|
| `image` | 19,380 | 12,238 | 6,753 | 44 | 1,364 | 1,099 |
| `ocr` | 13,424 | 3,091 | 2,060 | 237 | 437 | 17 |
| `study` | 2,466 | 418 | 1,545 | 4,636 | 537 | 47 |
| `blind_rereading` | 3,681 | 1,530 | 627 | 1 | 210 | 886 |
| `catalogue` | 2,806 | 20 | 99 | 437 | 129 | 156 |
| `index` | 706 | 6 | 62 | 56 | 220 | 2 |
| `search` | 41 | 0 | 1 | 0 | 1 | 0 |
| `htr` | 7 | 0 | 0 | 0 | 0 | 0 |

## Who says it

| Speaker | Statements |
|---|---|
| named or given by kind | 39,666 |
| nobody wrote down who says it | 41,811 |

## From which archives

Grouped by the first words of the shelfmark, by this program. The database has no field yet for the archive that holds each document, so small archives are in the last row. More papers from one archive mean that we read more there, and not that more happened there.

| Archive or series | Sources | Statements | Of them, read on image |
|---|---|---|---|
| Gaceta de Madrid (BOE, historical collection) | 1,381 | 18,634 | 12% |
| Everything else: books, articles, press and other archives | 813 | 13,142 | 10% |
| Archivo General de Simancas | 399 | 5,277 | 98% |
| Archivo Histórico Nacional | 385 | 13,633 | 95% |
| Real Chancillería de Valladolid | 301 | 8,405 | 80% |
| Archivo de la Corona de Aragón | 257 | 14,682 | 99% |
| Archivo General de Navarra | 172 | 1,282 | 0% |
| Archivo General de Indias | 149 | 3,149 | 96% |
| Archivo Histórico Diocesano de San Sebastián, and the parish index of Euskadi | 81 | 651 | 0% |
| Archives départementales, France | 54 | 587 | 84% |
| Diocesan archive of Palencia | 43 | 275 | 0% |
| Boletines Oficiales de provincia | 36 | 330 | 55% |
| Provincial historical archives | 36 | 216 | 21% |
| Archivo Histórico de la Nobleza | 30 | 995 | 97% |
| Municipal archive of Errenteria | 23 | 219 | 97% |

## Kinds of source

| Kind | Sources |
|---|---|
| `gazette` | 1,408 |
| `case_file` | 1,034 |
| `register` | 436 |
| `royal_order` | 287 |
| `parish_entry` | 223 |
| `press` | 174 |
| `article` | 168 |
| `book` | 124 |
| `letter` | 114 |
| `catalogue` | 78 |
| `not_stated` | 36 |
| `early_print` | 33 |
| `other` | 26 |
| `database` | 15 |
| `own_report` | 4 |

3,550 of 4,160 have a link. 610 have only their reference. 414 documents are known only through somebody who cites them (`primary_sources`).

## Words copied from documents

| Whose words | Taken from | Passages |
|---|---|---|
| `document` | `image` | 8,403 |
| `document` | `ocr` | 2,195 |
| `unclear` | `edition_or_study` | 1,647 |
| `unclear` | `ocr` | 223 |
| `archive_staff` | `catalogue` | 189 |
| `document` | `edition_or_study` | 55 |
| `archive_staff` | `index` | 41 |
| `unclear` | `image` | 23 |
| `archive_staff` | `search_result` | 2 |

The words of a modern edition or study belong to somebody else: only the reference is here (`text_state`).

## People, by their best source

| Code in `persons.verification` | People |
|---|---|
| `image` | 9,347 |
| `indirect` | 3,877 |
| `htr_ocr` | 3,292 |
| `reread` | 57 |

## What has been checked, and by whom

- **By a person:** 15 readings of arguments were accepted by the owner of the project (`argument_readings.checked_by`). Nothing else records a check by a person.
- **Two readings of one passage, compared:** 23. They agree in 15 and differ in 8. The difference is written in `passage_checks`. It is too few to give a rate of error.
- **Statements against our own reading reports, by an AI model, on 23 December 2026:** 257 taken at random, with 6 errors (2%) and 19 inaccuracies (7%), all corrected. It compares with the report, not with the manuscript, and it was done on the first version. What was added later has not had such a check.
- **Two AI coders with the same documents and the same guide, on 24 December 2026:** they agreed on 26% to 68% of the codes, depending on the field. The guide was mended afterwards. The agreement has not been measured again.
- **Places:** 1,432 of 2,302 are marked as compared with a gazetteer. The rest have coordinates from the memory of an AI model.

## Corrections

3,007 corrections are kept in the table `corrections`, with the value before, the value after and the reason.

| Cause | Corrections |
|---|---|
| `omitted_context` | 2,428 |
| `misreading` | 209 |
| `wrong_inference` | 157 |
| `entry` | 129 |
| `catalogue` | 40 |
| `already_published` | 27 |
| `identity` | 17 |

| Standing of statements (`status`) | Statements |
|---|---|
| `current` | 103,223 |
| `provisional` | 1,645 |
| `disputed` | 173 |
| `corrected` | 109 |
| `refuted` | 38 |
| `overruled` | 12 |
| `superseded` | 2 |

## What this report cannot say

- **What we did not read.** `searches` has 22 searches, and only 1 say how many units were read. No count here shows how common anything was.
- **How many errors there are.** Nobody has measured it against the documents. `docs/BLANK_SPACES.md` says what is missing and why.
- **Which exact model read each early batch.** See `docs/AI_METHOD.md`.
