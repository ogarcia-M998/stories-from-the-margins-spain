# The comparison group of the Gaceta, widened to 150 notices in 1873-1908

A further 110 court notices about anybody, drawn at random and read on the page image on 26 December 2026. With the 40 of the [first file](../gaceta-comparacion-01/report.md) that fall in the same years, they make 150 notices, from 150 different issues, naming 227 people (158 accused).

**This is a comparison group. It is not part of the collection of people set apart.** Being in this file says nothing about belonging to any group. It must not be drawn on the map, the timeline or the people search, and must not enter any count of persons, events or cases. That is why it is a file of its own, with no persons, events or claims.

## How to join the two files

They have the same columns. Take both `comparison.csv` files and keep the rows with `gaceta_date` from 1873-01-01 on. No notice is in both. **Count notices by `notice_id`, not by row**: there is one row for each person.

| Years | Notices read | Criminal notices the program counted in the sampled issues | Sampled issues |
|---|---|---|---|
| 1873-1879 | 38 | 1,602 | 119 |
| 1880-1889 | 38 | 2,616 | 159 |
| 1890-1899 | 37 | 2,532 | 159 |
| 1900-1908 | 37 | 3,135 | 146 |

The four periods have nearly the same number of notices here, but not in the Gaceta. To speak of 1873-1908 as a whole, weight each period by the third column.

## What it can and cannot show

- 150 notices give a share of the whole with a margin of up to about 8 points on each side. Each period alone, with 37 or 38, has up to about 16. A difference smaller than that is not a finding.
- It cannot show how many people were prosecuted, nor whether one group was prosecuted more than another.
- Somebody here may have been a quincallero whose notice does not give the trade.
- One notice at most was taken from each issue, so a notice in an issue with few of them had more chance of being drawn.
- No comparison with the quincalleros has been worked out here.

## How the notices were drawn

The same draw as the first file, seed 18500101, continued down the same list for each decade. The first notices of the longer list were checked to be the same as before.

Passed over, and the next one in the list taken:

- **Before 1873**, in the list of the 1870s: orders 17, 21, 28, 30, 33, 43 and 44.
- **Names a quincallero**: 1870s, order 35 (26 July 1873, Ciudad Real). Ramón Avellán is «de oficio quinquillero ambulante». The word stands among his marks, after the part that the program had taken as the notice. The database has him (P-6e21962015ee).
- **Not a criminal case**: 1880s, order 33 (12 November 1887, steps about a dead officer's mother); 1890s, orders 14 (27 March 1891, an inheritance) and 28 (10 October 1891, a debt); 1900s, order 35 (12 February 1906, a summons to serve in the Navy).

1880s, order 22 (an officer who overstayed his leave) and the notices on soldiers who did not join their unit were kept: the first file has such military cases too.

## How they were read

The columns and their meaning are those of the [first report](../gaceta-comparacion-01/report.md#the-columns). Each notice was read once on the image, by one reader, and copied whole. The spelling is that of the page. `doubtful` gives what is not certain. Figures 3, 5 and 8 are easily taken for each other in the worn type of the 1870s and 1880s, so an age may be wrong where nothing is noted. The rest of each page was not read.

- GC-1870-39: the first lines were not copied.
- GC-1880-34: the right edge is blurred and two words cannot be read.
- GC-1880-20: three unknown men share one row, because the notice gives nothing that tells them apart.
- GC-1900-28: the notice first prints a woman's name and then a man's, with a man's description.
- When a notice calls somebody to declare in a case against another person and does not say as what, the role is `witness` and `other` says so.

## Men and women accused together

Four of the 150 notices accuse a man and a woman together: GC-1890-11, GC-1890-24, GC-1890-39 and GC-1900-22. The number is too small for more than an order of size.

## People named with a word for a group

By name they are not in release 6.0.45. They are leads for whoever collects those groups:

- GC-1880-23, Gaceta of 27 November 1886, Úbeda: Francisco Cortés Flores, conocido por Aniceto, «castellano nuevo», blacksmith, born in Pegalajar, without fixed residence.
- GC-1900-15, Gaceta of 15 August 1905, Moguer: «al gitano Francisco Fernández Ortiz», shearer, of Belmonte.
- GC-1890-34, Gaceta of 27 September 1893, Olivenza: Víctor Acosta Moreno, «alias el gitano». A nickname does not say that he was one.

Seen beside drawn notices and not copied whole:

- Gaceta of 27 August 1905, page 6 of the file, Pamplona: Felipe Alunda y Urrutia, «de raza gitana», 36, shearer, born in Saldias, of Rubieta, for serious wounds to his brother Pedro José Alunda and to Pedro José's wife, Fernanda Urrutia.
- Gaceta of 10 June 1878, page 11, Cañete: Manuel Vargas Leon, «de oficio gitano», of Caudete, 43.
- Gaceta of 28 February 1897, page 11, Marchena: José Romero Rodríguez, conocido por el Bizco, his wife María García, «gitana», Josefa García and Antonio Moreno Díaz, for theft of animals.

## What has no field yet

The whole text of each notice is in the file, so clerks, judges, sentences, terms, stolen goods, animals and their marks, and streets can be taken from it later without going back to the image.
