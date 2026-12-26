# Ages in the Gaceta de Madrid, read again on the page image without seeing ours

Read on 26 December 2026 by Claude (`claude-opus-5-6`). Nobody else has checked it. The first readings were made from the text that a machine recognised (OCR), also with Claude. **Same family of model, so this compares two readings. It does not prove that the second is right**, but the page image is printed, large and clear, and each different number was looked at twice, the second time at 300 dots per inch.

## Result

72 ages were drawn at random from the notices of 1870 to 1889.

| | Ages | Of the 62 read |
|---|---|---|
| The same | 49 | 79% |
| **Another number** | **5** | **8% (between 3% and 18%)** |
| **The notice gives two ages, "28 a 30", and we kept only one** | **8** | **13% (between 7% and 23%)** |
| Not read: the program did not find the name on the page | 9 | |
| Left out: the page had been seen before | 1 | |

The ranges are 95% intervals (Wilson). They hold for ages read by machine in notices of those twenty years, and for nothing else: not for names, trades or places, nor for other sources. The 9 not found may be worse than the rest, because a page where the machine misreads the name probably has its numbers misread too.

- **Digits are what fails.** Five was read as three or six, two as three or eight, one and eight as four and three, four as one. Ages written out in words had no wrong number.
- **"De 28 a 30 años" became 28.** That hides a doubt which the paper states.

## Three more, found by the report of contradictions

`tools/anomalies.py` lists people whose ages cannot all be right. The pages of two of them were opened, and there was no contradiction in the papers. Both were machine misreadings:

- **Nicolás Guadalupe Rodríguez y Gómez**, glass seller of Madrid: we had 34 in January 1878 and 64 in May. Both notices print 54.
- **Valentina Cipriana Cabezudo Fernández**: we had 51 in May 1879 and 61 in August. Both notices print 51.

These three were chosen because they looked wrong, so they are not in the figures above.

## What the pages say

| Person | We had | The page | Words | Notice | Page |
|---|---|---|---|---|---|
| Mariano Valverde Gómez | 31 | 51 | «como de 51 años de edad» | Gaceta de Madrid, 1875/215 | 329 |
| Francisco Ubeda y Ortolá | 33 | 22 | «de 22 años de edad» | Gaceta de Madrid, 1875/019 | 160 |
| Miguel Jiménez Ríos | 43 | 18 | «de 18 años» | Gaceta de Madrid, 1885/230 | 524 |
| Juan Tejada | 21 | 24 | «como de unos 24 años» | Gaceta de Madrid, 1877/274 | 9 |
| Francisco Dochao Fernández | 38 | 32 | «de 32 años» | Gaceta de Madrid, 1880/274 | 1096 |
| Valentina Cipriana Cabezudo Fernández | 61 | 51 | «de 51 años de edad» | Gaceta de Madrid, 1879/224 | 513 |
| Nicolás Guadalupe Rodríguez y Gómez | 34 | 54 | «de 54 años» | Gaceta de Madrid, 1878/012 | 98 |
| Nicolás Guadalupe Rodríguez y Gómez | 64 | 54 | «de 54 años de edad» | Gaceta de Madrid, 1878/131 | 391 |
| Toribio Rodríguez Aguilar | 40 | 40-44 | «como de unos cuarenta á cuarenta y cuatro años» | Gaceta de Madrid, 1889/224 | 510 ó 511 |
| Teresa | 19 | 19-20 | «de 19 á 20 años de edad» | Gaceta de Madrid, 1886/233 | 575 |
| Manuel , ó Julián Díez | 28 | 28-30 | «de 28 á 30 años de edad» | Gaceta de Madrid, 1886/233 | 575 |
| Pedro Pérez García | 18 | 18-20 | «de diez y ocho á veinte años de edad» | Gaceta de Madrid, 1887/224 | 445 |
| Luisa la Cordobesa | 28 | 28-30 | «de veinte y ocho á treinta años» | Gaceta de Madrid, 1888/191 | 97 |
| Joaquín Gómez | 28 | 28-30 | «de unos 28 á 30 años de edad» | Gaceta de Madrid, 1886/004 | 35 |
| Andrés Gallego García | 60 | 58-60 | «de 58 á 60 años de edad» | Gaceta de Madrid, 1883/343 | 758 |
| Maximino Virosta | 11 | 11-12 | «de once á doce años de edad» | Gaceta de Madrid, 1887/292 | 206 |

The 13 that differ in the sample and these 3 are corrected in this batch. The old claims stay, marked `corrected`.

## Contradictions looked at on the page and still there

The papers themselves disagree, so nothing is corrected:

- **José Moreno Sanz**: the Gaceta of 29 August 1899 prints «de treinta y tres años». The provincial bulletin, which was not opened, is entered with 23.
- **Isabel Moreno Sánchez**: «de cincuenta y cuatro años», widow, daughter of Julián and Rosa (28 December 1899); «cuarenta y cinco años», widow, daughter of Julián and Rosa (4 September 1908).
- **Juan Antonio Herrera Hernández**: «de treinta y un años», son of Bernardo and Juana, married, of Salamanca (23 July 1900); «de veintitrés años», son of Bernardo and Juana, married to Antonia Jiménez Hernández, of Salamanca (25 September 1901).
- **José Virosta Fernández**: «de cincuenta y seis años, viudo» (3 September 1901). The other notices were not opened.
- **Cándida and Cándido Palacios León**: two printings of one summons, both aged twenty, of Becerril de Campos, living on the road with Miguel González Fuertes, for the theft of one box from Hilario González Caño. The first (11 March 1905) prints «Cándida […] hija de Manuel y Felisa» and «Calixta». The second (24 March 1905) prints «Cándido […] hijo de Mariano y Felisa» and «Calixto». Probably one person whose sex one of the two notices misprints. Nothing here says which.
- **Luis Virosta Fernández**: the notice of 18 September 1875 calls him «el finado Luis Virosta», the late. An age of 38 dated in 1875 is therefore not his age in that year. His age was not found on the part of the page that was read, so the claim is left as it is.

## How the sample was drawn

From release 6.0.49: claims `age` that stand, read by `ocr`, in sources of type `gazette`, dated from 1870 to 1889, about somebody with a name, with a link to a PDF. There are 465. In order of identifier, `random.seed(20261226)` and `random.sample(…, 72)` in Python. It was drawn before `tools/blind_sample.py` existed, which takes in people without a name too and so gives other rows.

A program found each name in the machine text of the PDF and cut out the image around it. The reader saw the name and the cut, and not our age, and wrote all the readings down before comparing. For the 9 not found, our ages were seen when the program was mended, so they can no longer be read blind.

Two rows, 40 and 62, are two claims from one notice. [sample.csv](sample.csv) has the 72.

## What was not read

The rest of each page and of each notice. Only the age, and the words around it, were compared.

## What has no field yet

How many of our ages come from digits and how many from words. That would tell which ones to read again first.
