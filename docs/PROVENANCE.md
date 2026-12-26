# Where the data comes from: release 6.0.49

*Made by `python3 tools/provenance.py`, which counts the public database and nothing else. Do not edit by hand. The same figures are in `releases/<release>/provenance.json`. [En español](PROVENANCE.es.md).*

**In short.** AI models read the documents, entered them and summarised them, under human direction. **No person has compared this data with the documents as a whole.** Of the 78,156 statements entered from a reading, 60% were read on an image of the document. Of all 100,890 statements, 30,133 are linked to words copied from a source, and for 16,283 it has been judged that those words support them. For the rest you have the shelfmark, the page or image, and usually a link.

To follow one statement: `python3 tools/find.py show H-…` gives its source, its page, the words copied, who speaks and what was corrected.

## Who made each statement

| Statements | How many |
|---|---|
| all | 100,890 |
| entered from a reading | 78,156 |
| worked out by the program from other fields | 22,429 |
| from a decision, with its reason | 305 |

## How it was read

Only statements entered from a reading. "Read on an image" means that a model looked at the picture of the page. It does not mean that a person checked it.

| Code in `method` | Meaning | Statements | Share |
|---|---|---|---|
| `image` | Read on an image of the document | 39,671 | 51% |
| `ocr` | Read in text made by a machine (OCR) from print | 18,463 | 24% |
| `study` | Only a modern study or edition | 8,338 | 11% |
| `blind_rereading` | Read twice on the image, the second time without seeing the first, as the report says | 6,935 | 9% |
| `catalogue` | Only the archive's own description | 3,647 | 5% |
| `index` | Only an index | 1,052 | 1% |
| `search` | Only the results of a search | 43 | under 1% |
| `htr` | Read in text made by a machine from handwriting | 7 | under 1% |

## What supports it

| Code in `evidence` | Meaning | Statements | Share |
|---|---|---|---|
| `no_transcription_yet` | No transcription yet: only the page or image | 43,438 | 56% |
| `transcribed` | The words that support it are here and support it | 16,283 | 21% |
| `passage_not_judged` | Words of the document are linked, but nobody has judged whether they support it | 10,133 | 13% |
| `described` | Words of a cataloguer, an index or a study, not of the document | 3,290 | 4% |
| `inferred` | Our deduction, marked as such | 2,793 | 4% |
| `quote_unverified` | A quotation was given, and no report at hand shows it word for word | 2,219 | 3% |

3,039 quotations are listed in `unverified_quotes`, each with the reason.

### Both together

| Read | `no_transcription_yet` | `transcribed` | `passage_not_judged` | `described` | `inferred` | `quote_unverified` |
|---|---|---|---|---|---|---|
| `image` | 19,224 | 11,478 | 6,460 | 44 | 1,363 | 1,102 |
| `ocr` | 13,474 | 2,850 | 1,597 | 141 | 375 | 26 |
| `study` | 3,495 | 403 | 1,287 | 2,611 | 495 | 47 |
| `blind_rereading` | 3,681 | 1,530 | 627 | 1 | 210 | 886 |
| `catalogue` | 2,806 | 20 | 99 | 437 | 129 | 156 |
| `index` | 710 | 2 | 62 | 56 | 220 | 2 |
| `search` | 41 | 0 | 1 | 0 | 1 | 0 |
| `htr` | 7 | 0 | 0 | 0 | 0 | 0 |

## Who says it

| Speaker | Statements |
|---|---|
| named or given by kind | 36,372 |
| nobody wrote down who says it | 41,784 |

## From which archives

Grouped by the first words of the shelfmark, by this program. The database has no field yet for the archive that holds each document, so small archives are in the last row. More papers from one archive mean that we read more there, and not that more happened there.

| Archive or series | Sources | Statements | Of them, read on image |
|---|---|---|---|
| Gaceta de Madrid (BOE, historical collection) | 1,327 | 17,831 | 8% |
| Everything else: books, articles, press and other archives | 623 | 11,311 | 12% |
| Archivo General de Simancas | 399 | 5,277 | 98% |
| Archivo Histórico Nacional | 385 | 13,633 | 95% |
| Real Chancillería de Valladolid | 293 | 8,011 | 78% |
| Archivo de la Corona de Aragón | 257 | 14,682 | 99% |
| Archivo General de Navarra | 149 | 995 | 0% |
| Archivo General de Indias | 149 | 3,149 | 96% |
| Archivo Histórico Diocesano de San Sebastián, and the parish index of Euskadi | 81 | 651 | 0% |
| Archives départementales, France | 54 | 587 | 84% |
| Diocesan archive of Palencia | 43 | 275 | 0% |
| Provincial historical archives | 36 | 216 | 21% |
| Boletines Oficiales de provincia | 35 | 324 | 56% |
| Archivo Histórico de la Nobleza | 30 | 995 | 97% |
| Municipal archive of Errenteria | 23 | 219 | 97% |

## Kinds of source

| Kind | Sources |
|---|---|
| `gazette` | 1,352 |
| `case_file` | 1,014 |
| `register` | 435 |
| `royal_order` | 269 |
| `article` | 161 |
| `parish_entry` | 147 |
| `book` | 122 |
| `letter` | 110 |
| `press` | 86 |
| `catalogue` | 78 |
| `not_stated` | 36 |
| `early_print` | 32 |
| `other` | 23 |
| `database` | 15 |
| `own_report` | 4 |

3,274 of 3,884 have a link. 610 have only their reference. 282 documents are known only through somebody who cites them (`primary_sources`).

## Words copied from documents

| Whose words | Taken from | Passages |
|---|---|---|
| `document` | `image` | 8,115 |
| `document` | `ocr` | 2,065 |
| `unclear` | `edition_or_study` | 1,044 |
| `archive_staff` | `catalogue` | 189 |
| `unclear` | `ocr` | 164 |
| `document` | `edition_or_study` | 46 |
| `archive_staff` | `index` | 41 |
| `unclear` | `image` | 23 |
| `archive_staff` | `search_result` | 2 |

The words of a modern edition or study belong to somebody else: only the reference is here (`text_state`).

## People, by their best source

| Code in `persons.verification` | People |
|---|---|
| `image` | 9,104 |
| `indirect` | 3,528 |
| `htr_ocr` | 3,073 |
| `reread` | 57 |

## What has been checked, and by whom

- **By a person:** 15 readings of arguments were accepted by the owner of the project (`argument_readings.checked_by`). Nothing else records a check by a person.
- **Two readings of one passage, compared:** 23. They agree in 15 and differ in 8. The difference is written in `passage_checks`. It is too few to give a rate of error.
- **Statements against our own reading reports, by an AI model, on 23 December 2026:** 257 taken at random, with 6 errors (2%) and 19 inaccuracies (7%), all corrected. It compares with the report, not with the manuscript, and it was done on the first version. What was added later has not had such a check.
- **Two AI coders with the same documents and the same guide, on 24 December 2026:** they agreed on 26% to 68% of the codes, depending on the field. The guide was mended afterwards. The agreement has not been measured again.
- **Places:** 156 of 2,220 are marked as compared with a gazetteer. The rest have coordinates from the memory of an AI model.

## Corrections

2,946 corrections are kept in the table `corrections`, with the value before, the value after and the reason.

| Cause | Corrections |
|---|---|
| `omitted_context` | 2,390 |
| `misreading` | 193 |
| `wrong_inference` | 154 |
| `entry` | 127 |
| `catalogue` | 38 |
| `already_published` | 27 |
| `identity` | 17 |

| Standing of statements (`status`) | Statements |
|---|---|
| `current` | 98,930 |
| `provisional` | 1,645 |
| `disputed` | 173 |
| `corrected` | 93 |
| `refuted` | 35 |
| `overruled` | 12 |
| `superseded` | 2 |

## What this report cannot say

- **What we did not read.** `searches` has 22 searches, and only 1 say how many units were read. No count here shows how common anything was.
- **How many errors there are.** Nobody has measured it against the documents. `docs/BLANK_SPACES.md` says what is missing and why.
- **Which exact model read each early batch.** See `docs/AI_METHOD.md`.
