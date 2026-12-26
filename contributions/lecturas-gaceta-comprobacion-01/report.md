# A check, on the page image, of machine readings of the Gaceta

Another part of this project read court notices of the Gaceta de Madrid, 1873-1908, with an AI and coded them in two files: 139 people in travelling trades (120 notices), and 126 people in the notices that have the word quincallero or quinquillero (80 notices). No person had reviewed them. This is a check of a random part of them. **It adds no person or event to the database.**

## Result

48 notices were drawn at random, 24 from each file, and compared with the page image on 26 December 2026: 62 people.

| What was compared | Travelling trades: 26 people | The word: 36 people |
|---|---|---|
| Date, page, name, sex | no error | no error |
| The trade, or the word | no error | no error |
| Role in the case, civil or military court | no error | no error (this file has no column for the court) |
| Residence, whereabouts, marks | no error | no error, one doubt (14-1) |
| Whether the text says «ambulante» | **wrong in all 10 street sellers** | no error |
| Kind of notice (`tipo`) | wrong in 3 (10-1, 27-1, 113-1) | wrong in 2, of one notice (31-4, 31-5) |
| Place of the trade in the notice (`lugar`) | no error | wrong in 1 (46-1) |

- **Who the people are and what their trade is can be trusted**: no error in 62 people, which still leaves room for up to about 5 in 100.
- **`ambulante` must be coded again in the file of travelling trades before anybody counts with it.** It says «no» for all ten of the `vendedor` rows drawn, and all ten notices say «vendedor ambulante» or «vendedores ambulantes». If the column was meant to say something else there, the rules do not tell.
- **`tipo` needs a second look**: 4 of the 48 notices are given as edicts and order somebody's search, capture or arrest, which the rules of those files count as requisitoria.
- **People can be missing.** Notice 56 (19 March 1903, Saldaña) also describes a son, Eloy, a daughter, Luciana, and a small child, who have no row.

[checked.csv](checked.csv) has one row for each of the 62 people, with the words of the trade as they stand on the image, the error if there is one, and the link. **The rows that are not in it have not been checked** and stay as leads. They have not been entered.

## How it was done

- The notices were drawn by a program among the numbers of the two files, seed 20261226, 24 from each.
- Each notice was read once, by one reader, who had the coded row at hand. That makes it easier to miss an error than to find one.
- `lugar` and `tipo` were judged by the written rules of those files.
- The beginning of notice 59 (2 April 1904), on the page before, was not read. The rest of each page was not read.

## Words for a group, found on the way

Three of the travelling people are also called gitanos, or a gitana's son, in their notice. None is in release 6.0.45 by name.

- Emeterio García y Navarlaz, «gitano», shearer, of Lobera, born in Villarreal (Jaca), 23, married with two children; wanted for wounding. [Gaceta of 27 November 1885](https://www.boe.es/gazeta/dias/1885/11/27/pdfs/GMD-1885-331.pdf), page 11.
- Mariano de Motos Ferreruela, «gitano, tratante», 17, born in Valladolid; wanted for a shot and wounds. [Gaceta of 27 August 1905](https://www.boe.es/gazeta/dias/1905/08/27/pdfs/GMD-1905-239.pdf), page 7.
- Iluminado Paternino Moreno, shearer, 22, born in Puebla de Don Fadrique (Granada), «hijo de la gitana Dolores Moreno»; recruit wanted for desertion. [Gaceta of 19 October 1908](https://www.boe.es/gazeta/dias/1908/10/19/pdfs/GMD-1908-293.pdf), page 11.

Cristóbal Salazar (12 August 1876, page 9) «lleva patillas á lo gitano». That is said of his whiskers and not of him.
