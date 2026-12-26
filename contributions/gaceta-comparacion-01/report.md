# A comparison group for the quincallero notices of the Gaceta de Madrid

Sixty court notices about anybody, drawn at random, to set beside the notices that name a quincallero. Read on 25 December 2026.

**This is a comparison group. It is not part of the collection of people set apart.** Being in this file says nothing about belonging to any group. It must not be drawn on the map, the timeline or the people search, and must not enter any count of persons, events or cases. That is why it is a file of its own, with no persons, events or claims.

The sample is complete as planned: 60 notices, ten for each decade from the 1850s to the 1900s, naming 86 people (58 accused). No comparison with the quincalleros has been worked out here.

## What it can and cannot show

- **Ten notices per decade support only large contrasts, over the whole period.** They do not support a comparison between two decades.
- It cannot show how many people were prosecuted, nor whether one group was prosecuted more than another. It can only compare what the notices say about the people they name.
- For a fair comparison use the quincallero notices of the same sample of issues ([report](../quincalleros-gaceta-muestra-01/report.md)), or give each decade the same weight. The quincallero notices in the database do not follow the decades in the same proportions.
- Somebody here may have been a quincallero whose notice does not give the trade.
- A notice in the Gaceta usually looks for somebody whose whereabouts are unknown. That holds for both groups, and neither stands for all accused people.
- Nothing before 1850: the sampled issues of 1838-1849 have too few criminal notices.

## How the notices were drawn

- **From where.** The criminal notices that a program found in the automatic text of the 1,170 issues of the sample: 282 in the 1850s, 383 in the 1860s, 1,837 in the 1870s, 2,608 in the 1880s, 2,521 in the 1890s and 3,119 in the 1900s (1900-1908). The number of issues read in each decade is in the other report.
- **How.** At random, seed 18500101, a list in order for each decade, with at most one notice per issue. Notices in which the program saw a quincallero were left out before the draw. The first ten valid ones of each list were read.
- **Drawn and replaced by the next in the list:**
  - 1850s, order 5 (13 August 1851): civil, about a chaplaincy.
  - 1850s, order 11 (4 May 1857): civil, a testamentaría.
  - 1890s, order 1 (3 September 1898): civil, an inheritance.
  - 1870s, order 9 (3 July 1876, Aracena): it names «Cipriana la Quinquillera». The program had not recognised the word. She is already in the database (E-44261fad8540).
- No drawn issue was empty: every one opened and had its notice.

## How they were read

Each notice was read on the image of the page, names included, and its text copied from the image. The spelling is that of the page. Each was read once, by one reader. Where a letter or a figure is not certain, the column `doubtful` says so. The rest of each page was not read.

## The columns

- One row for each person. `notice_id` is shared by the people of one notice, and `people_in_notice` says how many they are. **Count notices by `notice_id`, not by row.**
- `not stated`: the notice does not say it. Nothing had to be marked as impossible to read.
- `criminal_notices_in_issue`: how many the program counted in the whole issue. It is an estimate.
- `role`: accused, witness, victim, complainant or mentioned. "Accused" includes people already sentenced. In GC-1890-05 the notice calls a priest to declare and does not say as what: he is entered as witness, with that remark.
- `offence` is what the notice says the case is about, not a proven fact.
- `sex` is taken from the words of the notice (el, la, casado, casada).
- `group_word`: the word for a group that the notice itself uses, or `none`. No group is inferred from a surname.
- `vecino_of` also holds the last known home, or the place where the person was staying.

## People named with a word for a group

By name they are not in release 6.0.40 of the database. They are leads for whoever collects those groups:

- GC-1870-11, Gaceta of 18 November 1878, Hellín: «al gitano Antonio, conocido por el Gurique».
- GC-1880-01, Gaceta of 15 October 1887, Orihuela: Juan José Santiago Hernández, alias Badanas, called gitano.
- GC-1850-06, Gaceta of 22 March 1858: José Martinez and Pedro Martinez, called maragatos.

Seen beside drawn notices and not copied: a «gitana … Reyes Filigrana» and her husband (9 February 1879, Cabra) and a gitano «Agustín ó Joaquín» (26 December 1892, Badajoz).

## What has no field yet

The whole text of each notice is in the file, so clerks, judges, sentences, fines, stolen animals and their marks, streets and terms can be taken from it later without going back to the image.
