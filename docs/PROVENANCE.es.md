# De dónde vienen los datos: versión 6.0.50

*Lo hace `python3 tools/provenance.py --es`, que cuenta la base pública y nada más. No se edita a mano. [In English](PROVENANCE.md).*

**En breve.** Modelos de IA leyeron los documentos, los introdujeron y los resumieron, bajo dirección humana. **Ninguna persona ha comparado estos datos con los documentos en su conjunto.** De las 85.041 afirmaciones introducidas desde una lectura, el 59 % se leyó en una imagen del documento. De las 109.061 afirmaciones que hay en total, 37.709 están enlazadas con palabras copiadas de una fuente, y en 18.756 se ha juzgado que esas palabras las apoyan. De las demás tienes la signatura, la página o la imagen, y casi siempre un enlace.

Para seguir una afirmación: `python3 tools/find.py show H-…` da su fuente, su página, las palabras copiadas, quién habla y qué se corrigió.

## Quién hizo cada afirmación

| Afirmaciones | Cuántas |
|---|---|
| todas | 109.061 |
| introducidas desde una lectura | 85.041 |
| calculadas por el programa a partir de otros campos | 23.715 |
| de una decisión, con su razón | 305 |

## Cómo se leyó

Solo las afirmaciones introducidas desde una lectura. «Leído en una imagen» quiere decir que un modelo miró la imagen de la página. No quiere decir que lo haya comprobado una persona.

| Código en `method` | Significado | Afirmaciones | Parte |
|---|---|---|---|
| `image` | Leído en una imagen del documento | 43.483 | 51 % |
| `ocr` | Leído en texto que una máquina reconoció en un impreso (OCR) | 19.266 | 23 % |
| `study` | Solo un estudio o una edición modernos | 10.608 | 12 % |
| `blind_rereading` | Leído dos veces en la imagen, la segunda sin ver la primera, según dice el informe | 6.935 | 8 % |
| `catalogue` | Solo la descripción del propio archivo | 3.647 | 4 % |
| `index` | Solo un índice | 1.052 | 1 % |
| `search` | Solo los resultados de una búsqueda | 43 | menos del 1 % |
| `htr` | Leído en texto que una máquina reconoció en un manuscrito | 7 | menos del 1 % |

## Qué la apoya

| Código en `evidence` | Significado | Afirmaciones | Parte |
|---|---|---|---|
| `no_transcription_yet` | Todavía sin transcripción: solo la página o la imagen | 42.708 | 50 % |
| `transcribed` | Las palabras que la apoyan están aquí y la apoyan | 18.756 | 22 % |
| `passage_not_judged` | Hay palabras del documento enlazadas, pero nadie ha juzgado si la apoyan | 12.523 | 15 % |
| `described` | Palabras de quien catalogó, de un índice o de un estudio, no del documento | 5.922 | 7 % |
| `inferred` | Deducción nuestra, marcada como tal | 2.925 | 3 % |
| `quote_unverified` | Se dio una cita, y ningún informe a mano la muestra palabra por palabra | 2.207 | 3 % |

3.073 citas están en la lista `unverified_quotes`, cada una con su razón.

### Las dos cosas juntas

| Lectura | `no_transcription_yet` | `transcribed` | `passage_not_judged` | `described` | `inferred` | `quote_unverified` |
|---|---|---|---|---|---|---|
| `image` | 19.380 | 13.691 | 7.899 | 44 | 1.370 | 1.099 |
| `ocr` | 13.424 | 3.091 | 2.060 | 237 | 437 | 17 |
| `study` | 2.663 | 418 | 1.775 | 5.147 | 558 | 47 |
| `blind_rereading` | 3.681 | 1.530 | 627 | 1 | 210 | 886 |
| `catalogue` | 2.806 | 20 | 99 | 437 | 129 | 156 |
| `index` | 706 | 6 | 62 | 56 | 220 | 2 |
| `search` | 41 | 0 | 1 | 0 | 1 | 0 |
| `htr` | 7 | 0 | 0 | 0 | 0 | 0 |

## Quién lo dice

| Hablante | Afirmaciones |
|---|---|
| consta, por su nombre o por su clase | 43.173 |
| nadie anotó quién lo dice | 41.868 |

## De qué archivos

Este programa los agrupa por las primeras palabras de la signatura. La base no tiene todavía un campo para el archivo que guarda cada documento, así que los archivos pequeños están en la fila de «Todo lo demás». Que haya más papeles de un archivo quiere decir que leímos más allí, no que allí pasara más.

| Archivo o serie | Fuentes | Afirmaciones | De ellas, leídas en imagen |
|---|---|---|---|
| Gaceta de Madrid (BOE, colección histórica) | 1.402 | 21.225 | 22 % |
| Todo lo demás: libros, artículos, prensa y otros archivos | 842 | 13.494 | 10 % |
| Archivo General de Simancas | 407 | 5.323 | 97 % |
| Archivo Histórico Nacional | 385 | 13.633 | 95 % |
| Real Chancillería de Valladolid | 301 | 8.405 | 80 % |
| Archivo de la Corona de Aragón | 257 | 14.682 | 99 % |
| Archivo General de Navarra | 172 | 1.282 | 0 % |
| Archivo General de Indias | 149 | 3.149 | 96 % |
| Archivos históricos provinciales | 91 | 791 | 6 % |
| Archivo Histórico Diocesano de San Sebastián e índice sacramental de Euskadi | 81 | 651 | 0 % |
| Archivos departamentales de Francia | 54 | 587 | 84 % |
| Archivo diocesano de Palencia | 43 | 275 | 0 % |
| Boletines Oficiales de provincia | 36 | 330 | 55 % |
| Archivo Histórico de la Nobleza | 30 | 995 | 97 % |
| Archivo Municipal de Errenteria | 23 | 219 | 97 % |

## Clases de fuente

| Clase | Fuentes |
|---|---|
| `gazette` | 1.430 |
| `case_file` | 1.048 |
| `register` | 498 |
| `royal_order` | 289 |
| `parish_entry` | 223 |
| `press` | 174 |
| `article` | 171 |
| `book` | 127 |
| `letter` | 119 |
| `catalogue` | 78 |
| `not_stated` | 36 |
| `early_print` | 33 |
| `other` | 28 |
| `database` | 15 |
| `own_report` | 4 |

3.663 de 4.273 tienen enlace. 610 tienen solo su referencia. 505 documentos se conocen solo por alguien que los cita (`primary_sources`).

## Palabras copiadas de documentos

| De quién son | De dónde se tomaron | Pasajes |
|---|---|---|
| `document` | `image` | 8.704 |
| `document` | `ocr` | 2.195 |
| `unclear` | `edition_or_study` | 1.825 |
| `unclear` | `ocr` | 223 |
| `archive_staff` | `catalogue` | 189 |
| `document` | `edition_or_study` | 55 |
| `archive_staff` | `index` | 41 |
| `unclear` | `image` | 23 |
| `archive_staff` | `search_result` | 2 |

Las palabras de una edición o un estudio modernos son de otra persona: aquí está solo la referencia (`text_state`).

## Personas, por su mejor fuente

| Código en `persons.verification` | Personas |
|---|---|
| `image` | 10.091 |
| `indirect` | 4.179 |
| `htr_ocr` | 3.241 |
| `reread` | 57 |

## Qué se ha comprobado, y quién

- **Una persona:** la persona dueña del proyecto aceptó 15 lecturas de argumentos (`argument_readings.checked_by`). Nada más registra una comprobación hecha por una persona.
- **Dos lecturas de un mismo pasaje, comparadas:** 23. Coinciden en 15 y difieren en 8. La diferencia está escrita en `passage_checks`. Son muy pocas para dar una tasa de error.
- **Afirmaciones contra nuestros propios informes de lectura, por un modelo de IA, el 23 de diciembre de 2026:** 257 tomadas al azar, con 6 errores (2 %) y 19 inexactitudes (7 %), todos corregidos. Compara con el informe, no con el manuscrito, y se hizo en la primera versión. Lo añadido después no ha tenido una comprobación así.
- **Dos codificadores de IA con los mismos documentos y la misma guía, el 24 de diciembre de 2026:** coincidieron en entre el 26 % y el 68 % de los códigos, según el campo. Después se arregló la guía. El acuerdo no se ha vuelto a medir.
- **Lugares:** 1.441 de 2.381 constan como comparados con un nomenclátor. Los demás tienen coordenadas de la memoria de un modelo de IA.

## Correcciones

La tabla `corrections` guarda 3.121 correcciones, con el valor de antes, el de después y la razón.

| Causa | Correcciones |
|---|---|
| `omitted_context` | 2.476 |
| `misreading` | 275 |
| `wrong_inference` | 157 |
| `entry` | 129 |
| `catalogue` | 40 |
| `already_published` | 27 |
| `identity` | 17 |

| Estado de las afirmaciones (`status`) | Afirmaciones |
|---|---|
| `current` | 107.025 |
| `provisional` | 1.645 |
| `disputed` | 173 |
| `corrected` | 166 |
| `refuted` | 38 |
| `overruled` | 12 |
| `superseded` | 2 |

## Lo que este informe no puede decir

- **Lo que no leímos.** `searches` tiene 22 búsquedas, y de ellas dicen cuántas unidades se leyeron: 1. Ninguna cuenta de aquí dice si algo era frecuente.
- **Cuántos errores hay.** Nadie lo ha medido frente a los documentos. [BLANK_SPACES.es.md](BLANK_SPACES.es.md) dice qué falta y por qué.
- **Qué modelo exacto leyó cada uno de los primeros lotes.** Ver [AI_METHOD.es.md](AI_METHOD.es.md).
