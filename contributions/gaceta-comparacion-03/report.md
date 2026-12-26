# Court notices of the Gaceta that call a man and a woman together, without the word quincallero

29 criminal court notices of 1873-1908, read whole on the page image on 26 December 2026, with 65 people (59 accused, 4 called to declare, 2 asked whether they complain). In 27 of them a man and a woman are accused together. They serve to compare the couples and families called quincalleros with other men and women who appear in one notice.

**This is a comparison group. It is not part of the collection of people set apart.** Being in this file says nothing about belonging to any group. It must not be drawn on the map, the timeline or the people search, and must not enter any count of persons, events or cases.

## Do not join it to the other two files

The notices of [gaceta-comparacion-01](../gaceta-comparacion-01/report.md) and [02](../gaceta-comparacion-02/report.md) were drawn at random among all criminal notices. These were **chosen because they name both sexes**. So:

- They cannot say how often men and women appear together. For that use the 150 random notices: four of them accuse a man and a woman together (GC-1890-11, GC-1890-24, GC-1890-39, GC-1900-22).
- They can be used to compare how such notices are written: who comes first, whether a tie is stated, whether the woman is given a trade, what is said of each one's looks.
- 29 notices give any share with a margin of up to about 18 points on each side.

The file is called `mixed.csv`, not `comparison.csv`, and its notices are numbered GM, so that they are not mixed in by mistake. The columns are [those of the first file](../gaceta-comparacion-01/report.md#the-columns). There is one row for each person: count notices by `notice_id`.

| Years | Notices here | Candidates the program found |
|---|---|---|
| 1873-1879 | 3 | 51 |
| 1880-1889 | 10 | 85 |
| 1890-1899 | 7 | 76 |
| 1900-1908 | 9 | 127 |

## How they were found

1. A program went through the automatic text of the 9,885 criminal notices of the 583 sampled issues of 1873-1908. It left out those with the word quincallero and kept 339 where words for a woman, words for a man and a plural stood close together.
2. The 339 were put in random order (seed 18730101), and at most one was taken from each issue: 200 were left on the list. `draw_order` is the place in it.
3. The automatic text of the 200 was looked at. Most were false: the woman was somebody's mother, the words came from the next column, or the matter was an inheritance or a debt. 39 were opened on the image, and 29 call a man and a woman in the same notice.

**What this misses.** Notices whose automatic text is too broken for the program, and those we took for false in step 3 without opening them. A neighbouring notice that also calls a man and a woman was not taken, because it had not been drawn: for example Málaga, 14 January 1902, page 10 (Sebastián Molina Villodres and María Fernández Aguirre, both «vendedor» and «vendedora»), and Vera, 7 October 1901, page 15 (three witnesses).

One candidate was left out because the man is a quinquillero: Juan José Gómez Rubira and his wife María, 6 August 1881, whom the program had passed because the automatic text broke the word.

## What the notices say of the tie

In 12 of the 29 the notice states a tie between the man and the woman: husband and wife (GM-001, GM-034, GM-048, GM-070, GM-074, GM-143), «su querida» (GM-012), «hace vida marital» (GM-061), mother and son (GM-068), father and daughter (GM-025), parents and son (GM-123), sister and brother (GM-167). In GM-056 both have the same parents' names, and the notice does not say that they are siblings. In the others no tie is stated. We have not guessed one.

## How they were read

Each notice was read once on the image, by one reader, and copied whole, with the spelling of the page. `doubtful` gives what is not certain. The rest of each page was not read.

- GM-061: the judge's name and titles, before «Juez de instrucción», were not copied.
- GM-048 and part of GM-097 do not say as what the people are called. Their role is `witness`, and `doubtful` says so.
- GM-123: the notice names the father José and later calls him Angel.
- GM-156: the two people called are asked whether they complain of a tax collector, who is the accused and has his own row.
- GM-074: Tomás Orea del Amo may be the Tomás Orea de Lamo of GC-1890-08. It is not proved.

## A lead for the collection: five gitanos of 1874

The Gaceta of [30 August 1874](https://www.boe.es/gazeta/dias/1874/08/30/pdfs/GMD-1874-242.pdf), page 6, has this notice beside one that had been drawn. It was read on the image. It is not in `mixed.csv`: it was not the one drawn, and it belongs with the people called gitanos.

> D. Bonifacio Pato y Soto, Juez de primera instancia de Coin [so printed; the notice is dated at Coria] y su partido. Por el presente se cita y llama por el término de 20 dias al jitano llamado Manuel, álias Portugués, y á otro que le acompañaba en el pueblo de Casillas de Coria en los dias 19 y 20 de Abril último, cuyas señas se insertarán, para que comparezcan en este Juzgado á prestar la correspondiente indagatoria en la causa que en el mismo se instruye por hurto de caballerías en dicho Casillas, en la que se les ha declarado procesados. Asimismo se llama y cita por igual término á las gitanas María Fernandez Vega, Luisa Fernandez Vazquez y María Josefa Sanchez, las cuales han sido indagadas en dicha causa, y que á pesar de haber prestado caucion de presentarse todos los meses en este Juzgado no lo han verificado desde el 26 de Mayo último en que prestaron la caucion; apercibiendo á aquellos y á estas que de no comparecer dentro de dicho término les parará el perjuicio que haya lugar. Dado en Coria á 21 de Agosto de 1874.=Bonifacio Pato.=Por su mandado, Vicente García Nieto. Señas de los gitanos. Manuel, álias Portugués, soltero, de 22 años, de bastante estatura, moreno; viste pantalon de paño moruno con franja al costado, chaqueta de astracan negro. Otro gitano cuyo nombre se ignora, más edad, más bajo y delgado que el anterior; viste pantalon como paño blanco listado y de chaqueta como el antedicho.
