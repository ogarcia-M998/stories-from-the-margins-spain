# Example queries

*Written by `tools/queries.py`, which runs every query on the present build. Do not edit by hand.*

50 queries on `generated/marginalia.sqlite`, release 6.0.2. Each shows five rows at most. All fields and codes are in the [data dictionary](data-dictionary.md).

```python
import sqlite3
c = sqlite3.connect('file:generated/marginalia.sqlite?mode=ro', uri=True)
for row in c.execute(QUERY, {'person': 'P-86a5b3e6b3ed'}):
    print(row)
```

## Before you count

- `standing = 1` leaves out what was refuted, corrected or replaced, and the questions put to witnesses.
- Use `COUNT(DISTINCT …)`. Several papers can say the same thing.
- An empty field or a missing row means "not recorded". It never means "no" or zero.
- Show the number of sources beside every count. The database counts papers read, not people who lived.
- `assumed` lists what the program filled in. Do not count it as something a source says.
- If an identifier is not in `persons`, look for it in `records.id` and take its `person_id`: the two were joined.
- To show something in public, work on the public copy: it has the same rows and identifiers.

## Contents


**One life**

1. [A profile: everything recorded about one person, in order](#1-a-profile-everything-recorded-about-one-person-in-order)
2. [A route: the places of one life, for the map](#2-a-route-the-places-of-one-life-for-the-map)
3. [The lines between those places](#3-the-lines-between-those-places)
4. [Kin and other ties, with their time](#4-kin-and-other-ties-with-their-time)
5. [Every way the name is written, and which paper writes it so](#5-every-way-the-name-is-written-and-which-paper-writes-it-so)
6. [Trades and property through time](#6-trades-and-property-through-time)
7. [Dealings with authority: charge, ending, punishment, harm](#7-dealings-with-authority-charge-ending-punishment-harm)
8. [What a claim rests on](#8-what-a-claim-rests-on)

**Places and movement**

9. [Who passed through a place](#9-who-passed-through-a-place)
10. [How the people of a group moved](#10-how-the-people-of-a-group-moved)
11. [Who may have been in one place at one time](#11-who-may-have-been-in-one-place-at-one-time)
12. [Where people were born and where they were tried](#12-where-people-were-born-and-where-they-were-tried)

**Names and voices**

13. [Who applies a group name, and who denies it](#13-who-applies-a-group-name-and-who-denies-it)
14. [Which words were used for a group](#14-which-words-were-used-for-a-group)
15. [The first time a word is seen, in the words we have copied](#15-the-first-time-a-word-is-seen-in-the-words-we-have-copied)
16. [The other words that class a person](#16-the-other-words-that-class-a-person)
17. [What they opposed to it](#17-what-they-opposed-to-it)
18. [Who testified, and in whose name](#18-who-testified-and-in-whose-name)
19. [What people say of themselves, and whether they were free to speak](#19-what-people-say-of-themselves-and-whether-they-were-free-to-speak)

**Rules and events**

20. [Measures that touched a group](#20-measures-that-touched-a-group)
21. [What they did, and by what means](#21-what-they-did-and-by-what-means)
22. [A petition and the answer to it](#22-a-petition-and-the-answer-to-it)
23. [How large an event was, and who says so](#23-how-large-an-event-was-and-who-says-so)
24. [Events whose sources disagree](#24-events-whose-sources-disagree)

**Cases**

25. [Punishments, by sex and state](#25-punishments-by-sex-and-state)
26. [Convicted, and with no punishment recorded](#26-convicted-and-with-no-punishment-recorded)
27. [Punishments, by the papers that tell them and by period](#27-punishments-by-the-papers-that-tell-them-and-by-period)
28. [Punishments, by who decided](#28-punishments-by-who-decided)
29. [Offences, by sex](#29-offences-by-sex)
30. [Harms, and who says so](#30-harms-and-who-says-so)

**Work, money and institutions**

31. [Sums by kind, inside one system](#31-sums-by-kind-inside-one-system)
32. [Trades of women and of men](#32-trades-of-women-and-of-men)
33. [Wages by the day, by sex](#33-wages-by-the-day-by-sex)
34. [Stays in convents, hospitals, prisons and refuges](#34-stays-in-convents-hospitals-prisons-and-refuges)
35. [Ties that are not kinship](#35-ties-that-are-not-kinship)

**Women and men**

36. [Women and men who carry one name, compared](#36-women-and-men-who-carry-one-name-compared)
37. [Charges that may be gendered](#37-charges-that-may-be-gendered)
38. [Inside one community: who is charged, punished, harmed or paid](#38-inside-one-community-who-is-charged-punished-harmed-or-paid)
39. [Belonging: who gives the name to women and to men](#39-belonging-who-gives-the-name-to-women-and-to-men)
40. [Belonging: does the child of a named mother, or a named father, carry the name?](#40-belonging-does-the-child-of-a-named-mother-or-a-named-father-carry-the-name)
41. [Kin who do not carry the name](#41-kin-who-do-not-carry-the-name)
42. [Where somebody gives sex as the reason](#42-where-somebody-gives-sex-as-the-reason)

**What we know and do not know**

43. [A timeline beside the reading behind it](#43-a-timeline-beside-the-reading-behind-it)
44. [Texts ready for a page, in Spanish and in English](#44-texts-ready-for-a-page-in-spanish-and-in-english)
45. [What has no English yet](#45-what-has-no-english-yet)
46. [What was searched, and what was not found](#46-what-was-searched-and-what-was-not-found)
47. [What the claims rest on](#47-what-the-claims-rest-on)
48. [Documents to read first](#48-documents-to-read-first)
49. [People who may be one person](#49-people-who-may-be-one-person)
50. [A hypothesis, with what speaks for and against it](#50-a-hypothesis-with-what-speaks-for-and-against-it)

## 1. A profile: everything recorded about one person, in order

Every row says who speaks and where. Rows with `standing = 0` were refuted or replaced: they are shown so that nobody is surprised. Change the identifier.

```sql
SELECT position,what,was_there,stance,value,other,date_text,date_kind,place,speaker,modality,standing,source_id,page
FROM v_life
WHERE person_id=:person
ORDER BY position
```

147 rows. First five:

| position | what | was_there | stance | value | other | date_text | date_kind | place | speaker | modality | standing | source_id | page |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | takes_part_in | unknown |  | author | Rafael Martí y Rafael Valls esconden plata y joyas antes de que los prendan | 1677..1678 | unknown | Palma de Mallorca |  | recorded | 1 | F-e9ad9bf8ff95 | ff. 24-25v, img 50-54 |
| 2 | takes_part_in | unknown |  | beneficiary | Presas de la casa de Mateo Roca avisan por escrito a sus familias de que confiesen | 1678 |  | Palma de Mallorca |  | recorded | 1 | F-89ddc9807b12 | ff. 151v-152, img 320-321 |
| 3 | takes_part_in | unknown |  | witness | Una familia renuncia a huir por falta de dinero y por sus hijas | 1680..1682 | unknown | Palma de Mallorca |  | recorded | 1 | F-c9869440a7cc | imgs 32, 66-67, 124, 147-148 y 169-170 |
| 4 | tied_to |  |  | la galanteaba | Margarita Valls | 1681..1682 | unknown |  |  | recorded | 1 | F-bb1c73ad1765 | img 202-203 |
| 5 | takes_part_in | no |  | author | Los hermanos Tarongí y Rafael Joaquín Valls salen de Palma hacia Valencia | 1682-05 |  | Palma de Mallorca |  | recorded | 1 | F-6c09c5cde7be | img 102 y 107-108 |

## 2. A route: the places of one life, for the map

`was_there` says whether the source puts them there. The seat of a court is `no`. `order_from` says where the order comes from.

```sql
SELECT position,order_from,meaning,was_there,place_text,lat,lon,radius_km,date_text,date_kind,journey,sequence,place_confidence,source_id
FROM v_stops
WHERE who_id=:person AND stands=1
ORDER BY position
```

77 rows. First five:

| position | order_from | meaning | was_there | place_text | lat | lon | radius_km | date_text | date_kind | journey | sequence | place_confidence | source_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | date | event_alleged | unknown | Palma de Mallorca | 39.57 | 2.65 | 3.0 | 1677..1678 | unknown |  |  |  | F-e9ad9bf8ff95 |
| 2 | date | event_alleged | unknown | Palma de Mallorca | 39.57 | 2.65 | 3.0 | 1678 |  |  |  |  | F-89ddc9807b12 |
| 3 | date | event_alleged | unknown | Palma de Mallorca | 39.57 | 2.65 | 3.0 | 1680..1682 | unknown |  |  |  | F-c9869440a7cc |
| 4 | date | decided_there | no | Palma de Mallorca | 39.57 | 2.65 | 3.0 | 1682-05 |  |  |  |  | F-6c09c5cde7be |
| 5 | date | order_applied_there | unknown | Valencia | 39.47 | -0.38 | 3.0 | 1682-05 |  |  |  |  | F-6c09c5cde7be |

## 3. The lines between those places

Draw only `draw = 1`, and draw differently what the source tells (`recorded_journey`, `told_order`) and what only we join (`date_order`, `from_origin`). A line is never the road they took.

```sql
SELECT from_place,from_date,to_place,to_date,how,draw,weakest_presence,track
FROM v_route_steps
WHERE who_id=:person
ORDER BY track,from_position
```

8 rows. First five:

| from_place | from_date | to_place | to_date | how | draw | weakest_presence | track |
|---|---|---|---|---|---|---|---|
| Palma de Mallorca | 1698-06 | Alicante | 1698 | order_unknown | 0 | stated | dated |
| Palma de Mallorca | 1698-06 | Maó (Menorca) | 1704 | date_order | 1 | stated | dated |
| Maó (Menorca) | 1712 | Ciutadella (Menorca) | 1712..1713 | order_unknown | 0 | stated | dated |
| Ciutadella (Menorca) | 1712..1713 | Menorca | 1715 | date_order | 1 | stated | dated |
| Menorca | 1715 | Palma de Mallorca | 1723-01-08 | date_order | 1 | stated | dated |

## 4. Kin and other ties, with their time

`possibly_same` is not a tie and is not here. `attested_on` is the date of the document.

```sql
SELECT subject_label,predicate,tie_kind,object_label,value,basis,probability,date_text,attested_on,source_id,status
FROM v_ties
WHERE :person IN(subject,object) AND standing=1
ORDER BY date_from IS NULL,date_from,attested_on
```

48 rows. First five:

| subject_label | predicate | tie_kind | object_label | value | basis | probability | date_text | attested_on | source_id | status |
|---|---|---|---|---|---|---|---|---|---|---|
| Rafael Joaquín Valls | tied_to |  | Margarita Valls | la galanteaba | written |  | 1681..1682 | 1672..1691 | F-bb1c73ad1765 | current |
| Rafael Joaquín Valls | stays_in |  | Cárceles secretas de la Inquisición de Mallorca, en Palma | prisoner |  |  | 1688 |  | F-1fc78bba839a | current |
| Rafael Joaquín Valls | accuses |  | Agustín Cortés mayor |  | written |  | 1688..1690 | 1688..1690 | F-c9869440a7cc | current |
| Rafael Joaquín Valls | stays_in |  | Galeras del rey, adonde la Inquisición de Mallorca envía condenados | forced |  |  | 1691..1694-07-28 | 1694 | F-074b5d9d60ad | current |
| Rafael Joaquín Valls | stays_in |  | Galeras del rey, adonde la Inquisición de Mallorca envía condenados | forced |  |  | 1691..1698 | 1706..1723 | F-dd02f61ac04d | current |

## 5. Every way the name is written, and which paper writes it so

To find a person by any spelling, compare `loose_key` with the name in small letters and without accents: it puts Joseph and José, x and j, b and v together. It finds candidates; it does not prove that they are the same person.

```sql
SELECT n.wording,n.type,n.speaker,n.source_basis,n.source_id,s.shelfmark,n.person_id,o.person_id found_by_a_similar_name
FROM names n LEFT JOIN sources s ON s.id=n.source_id LEFT JOIN names o ON o.loose_key=n.loose_key AND o.person_id<>n.person_id
WHERE n.person_id=:person
GROUP BY n.rowid,o.person_id
ORDER BY n.type,n.wording
```

13 rows. First five:

| wording | type | speaker | source_basis | source_id | shelfmark | person_id | found_by_a_similar_name |
|---|---|---|---|---|---|---|---|
| Valls menor | alias |  | not_recorded |  |  | P-86a5b3e6b3ed |  |
| Rafael Joaquín Valls | main |  | only_source | F-bb1c73ad1765 | AHN, Inquisición, 1708, Exp.21 | P-86a5b3e6b3ed |  |
| Rafael Joaquín Valls | main |  | not_recorded |  |  | P-86a5b3e6b3ed |  |
| Rafael Joaquín Valls | main |  | not_recorded |  |  | P-86a5b3e6b3ed |  |
| Rafael Joaquín Valls | main |  | not_recorded |  |  | P-86a5b3e6b3ed |  |

## 6. Trades and property through time

`term` is the word of the source for the trade.

```sql
SELECT predicate,value,term,date_text,place_text,speaker,modality,source_id,page
FROM claims
WHERE subject=:person AND predicate IN('occupation','property','signature','condition') AND standing=1
ORDER BY sort_date IS NULL,sort_date,id
```

11 rows. First five:

| predicate | value | term | date_text | place_text | speaker | modality | source_id | page |
|---|---|---|---|---|---|---|---|---|
| occupation | botiguero |  | 1688-03-20 |  |  | recorded | F-6d7dc73e3df1 | imgs 199-206 |
| property | alquila con su mujer una tienda |  | 1698~ |  | self | alleged | F-dd02f61ac04d | f. 137r; img 275 |
| occupation | escribano del Depósito Real en casa de Conrado |  | 1698..1712 |  | self | alleged | F-dd02f61ac04d | f. 137r, img 275 |
| occupation | escribano del Depósito Real en casa de Conrado |  | 1698..1723 |  | self | alleged | F-dd02f61ac04d | f. 137r-v |
| occupation | tendero |  | 1698..1723 |  | self | alleged | F-dd02f61ac04d | f. 137r, img 275 |

## 7. Dealings with authority: charge, ending, punishment, harm

One list. Two rulings of one case may both be here: `standing` leaves out the one that was replaced.

```sql
SELECT measure,code,stance,detail,date_from,office,office_basis,speaker,modality,status,source_id
FROM cases
WHERE who_id=:person AND standing=1
ORDER BY date_from
```

25 rows. First five:

| measure | code | stance | detail | date_from | office | office_basis | speaker | modality | status | source_id |
|---|---|---|---|---|---|---|---|---|---|---|
| offence | judaizing |  |  | 1688-01-01 |  |  | inquisition | charged | current | F-6c09c5cde7be |
| offence | judaizing |  |  | 1691-01-01 |  |  |  | ruled | current | F-e9ad9bf8ff95 |
| offence | judaizing |  |  | 1691-01-01 |  |  |  | ruled | current | F-dd02f61ac04d |
| offence | judaizing |  |  | 1691-01-01 |  |  | self | alleged | current | F-dd02f61ac04d |
| outcome | convicted |  |  | 1691-01-01 |  |  |  | recorded | current | F-dd02f61ac04d |

## 8. What a claim rests on

The words of the document beside the claim. Start here to check us.

```sql
SELECT predicate,value,evidence,relation,words,words_by,read_from,shelfmark,claim_page
FROM v_claim_evidence
WHERE subject=:person AND standing=1
ORDER BY evidence DESC,claim_id
```

119 rows. First five:

| predicate | value | evidence | relation | words | words_by | read_from | shelfmark | claim_page |
|---|---|---|---|---|---|---|---|---|
| sentence | siete años de galeras | transcribed | supports | fui condenado â siete años de Galera | document | image | AHN, Inquisición, 1715, Exp.5 | f. 136r, img 273 |
| testimony | Contó que había encontrado a un capitán inglés | transcribed | supports | havia encontrado á un Capitan Ingles | document | image | AHN, Inquisición, 1714, Exp.10 | img 29 |
| occupation | escribano del Depósito Real en casa de Conrado | transcribed | supports | yo entrè en casa del S(eño)r Conrrado por Escrivano del Deposito Real | document | image | AHN, Inquisición, 1715, Exp.5 | f. 137r-v |
| appearance | flaco, alto, blanco de cara, pelo negro lacio y largo | transcribed | supports | flaco largo, y blanco de cara, pelo negro laso y largo, de mediana estatura | document | image | AHN, Inquisición, 1709, Exp.3 | f. 6v-9r, imgs 20-25 |
| appearance | flaco, largo, blanco de cara, de pelo negro lacio y largo | transcribed | supports | flaco, largo, y blanco de Cara, pelo negro lazio, y largo, de mediana estatura | document | image | AHN, Inquisición, 1713, Exp.1 | imgs 21-26 |

## 9. Who passed through a place

Counts by meaning. A court seat is not a place where people were: `was_there` keeps it apart. Change the place: its identifiers are in `places`.

```sql
SELECT meaning,was_there,COUNT(DISTINCT who_id) AS people,COUNT(DISTINCT source_id) AS sources,MIN(date_from) AS first_here,MAX(date_to) AS last_here
FROM stops
WHERE place_id='L-zaragoza-zaragoza' AND who_kind='person' AND stands=1
GROUP BY 1,2
ORDER BY people DESC,1
```

26 rows. First five:

| meaning | was_there | people | sources | first_here | last_here |
|---|---|---|---|---|---|
| decided_there | no | 36 | 10 | 1425-01-12 | 1764-12-31 |
| took_part_in_event | unknown | 33 | 10 | 1479-08-12 | 1771-12-31 |
| origin | origin | 17 | 19 |  |  |
| tried_by_an_authority_seated_there | no | 17 | 11 | 1478-01-01 | 1834-12-31 |
| event_alleged | unknown | 15 | 5 | 1676-01-01 | 1769-12-31 |

## 10. How the people of a group moved

`people` is how many recorded people the line rests on. It never measures a migration. `named_by` says whose label it is.

```sql
SELECT named_by,from_place,to_place,how,rests_on,SUM(people) AS people
FROM v_group_moves
WHERE group_code='OCC.QUINCALLERO' AND from_place_id IS NOT to_place_id
GROUP BY 1,2,3,4,5
ORDER BY people DESC,2,3
```

247 rows. First five:

| named_by | from_place | to_place | how | rests_on | people |
|---|---|---|---|---|---|
| period | Consuegra | Granátula | from_origin | legal | 2 |
| period | Cádiz | Sevilla | from_origin | legal | 2 |
| period | Dalías (Almería) | La Unión | from_origin | legal | 2 |
| period | Francia | Murcia | from_origin | legal | 2 |
| period | Osuna (Sevilla) | Sevilla, calle Conde Negro 13 | from_origin | legal | 2 |

## 11. Who may have been in one place at one time

Possible, never a meeting. The query asks for a town or village and for dates of a year at most.

```sql
SELECT place,place_type,COUNT(DISTINCT MIN(who_id,other_id)||MAX(who_id,other_id)) AS pairs,COUNT(DISTINCT CASE WHEN same_event=1 THEN MIN(who_id,other_id)||MAX(who_id,other_id) END) AS in_one_event
FROM v_same_place
WHERE place_type NOT IN('country','region','province') AND julianday(overlap_to)-julianday(overlap_from)<=366
GROUP BY 1,2
ORDER BY pairs DESC,1
```

258 rows. First five:

| place | place_type | pairs | in_one_event |
|---|---|---|---|
| Palma de Mallorca | city | 1769 | 0 |
| Barcelona | city | 181 | 0 |
| Madrid | city | 167 | 0 |
| Toledo | city | 130 | 0 |
| Niza | city | 126 | 0 |

## 12. Where people were born and where they were tried

Only first level places. `tried` is the seat of the court.

```sql
SELECT o.region AS born_in,t.region AS tried_in,COUNT(DISTINCT a.who_id) AS people
FROM stops a JOIN stops b ON b.who_id=a.who_id AND b.meaning='tried_by_an_authority_seated_there' JOIN places o ON o.id=a.place_id JOIN places t ON t.id=b.place_id
WHERE a.meaning IN('origin','born') AND a.stands=1 AND b.stands=1 AND o.region IS NOT NULL AND t.region IS NOT NULL
GROUP BY 1,2
ORDER BY people DESC,1,2
```

40 rows. First five:

| born_in | tried_in | people |
|---|---|---|
| Castilla-La Mancha | Castilla-La Mancha | 9 |
| Castilla-La Mancha | Castilla y León | 7 |
| Illes Balears | Comunidad de Madrid | 7 |
| Andalucía | Andalucía | 5 |
| Navarra | Navarra | 5 |

## 13. Who applies a group name, and who denies it

Run this before you write that somebody "was" something. The same person can be in several rows.

```sql
SELECT voice,speaker,stance,COUNT(DISTINCT who_id) AS people,COUNT(DISTINCT source_id) AS sources
FROM v_group_claims
WHERE group_code='COM.AGOTE' AND standing=1
GROUP BY 1,2,3
ORDER BY people DESC,1,2,3
```

28 rows. First five:

| voice | speaker | stance | people | sources |
|---|---|---|---|---|
| modern | cataloguer | affirms | 36 | 27 |
| ours | researcher | affirms | 31 | 24 |
| period_as_reported | neighbour | affirms | 27 | 24 |
| modern | scholar | affirms | 20 | 7 |
| period_as_reported | administration | affirms | 17 | 10 |

## 14. Which words were used for a group

Only words found between quotation marks, from speakers who apply them. `first_applied_here` is the first date in this database, not in history.

```sql
SELECT term,voice,n,sources,first_applied_here,last_applied_here
FROM v_terms
WHERE group_code='COM.GITANO'
ORDER BY sources DESC,n DESC,term
```

42 rows. First five:

| term | voice | n | sources | first_applied_here | last_applied_here |
|---|---|---|---|---|---|
| gitano | period | 24 | 14 | 1559-01-01 | 1908-10-11 |
| gitana | period | 9 | 8 | 1562-01-01 | 1906-07-27 |
| gitana | modern | 8 | 8 | 1609-06-04 | 1733-07-08 |
| gitanos | period | 16 | 6 | 1565-01-01 | 1912-04-02 |
| gitano | modern | 3 | 3 | 1586-06-19 | 1658-08-17 |

## 15. The first time a word is seen, in the words we have copied

It searches the passages themselves, whoever the word is applied to, and whether it is applied or denied. It is the first time **in what we have copied**, never the first time in history. Change the word: `%` stands for anything.

```sql
SELECT s.shelfmark,COALESCE(s.date,'date unknown') AS date_of_the_document,p.words_by,p.read_from,substr(p.text,MAX(1,instr(lower(p.text),'quinquill')-60),150) AS around_the_word
FROM passages p JOIN sources s ON s.id=p.source_id
WHERE lower(p.text) LIKE '%quinquill%'
ORDER BY s.date IS NULL,s.date,p.id
```

1039 rows. First five:

| shelfmark | date_of_the_document | words_by | read_from | around_the_word |
|---|---|---|---|---|
|  | 1678 | document | image | Pedimento de ley, para que no aya buoneros, ni quinquilleros en este Reyno. |
| AHN, Inquisición, 1808, Exp.9 | 1681-01..1681-11 | document | image | quinquillayre |
| AHN, Inquisición, 3725, Exp.208 | 1701..1800 | document | image | de oficio quinquillero |
| AHN, Inquisición, 3725, Exp.208 | 1701..1800 | document | image | )ral de Agres en d(ic)ho Reino de edad de 30 años de oficio Quinquillero por proposiciones viene votado en ple… |
| AHN, Inquisición, 3733, Exp.258 | 1720..1721 | document | image | tenian tienda de quinquille[ria] frente de d(ic)ha Casa |

## 16. The other words that class a person

The unmarked side: Old Christian, neighbour, of sound mind. Almost nobody writes it down, and that is itself worth knowing.

```sql
SELECT term,voice,n,sources,speakers,stances
FROM v_terms
WHERE group_code IS NULL
ORDER BY n DESC,term
```

6 rows. First five:

| term | voice | n | sources | speakers | stances |
|---|---|---|---|---|---|
| xpiano viejo | period | 2 | 2 | self,administration | compares,affirms |
| Christiana Vieja | period | 1 | 1 | witness | affirms |
| la Pobre viuda | period | 1 | 1 | complainant |  |
| muger bivda e nesçesytada | period | 1 | 1 | self |  |
| xpanos viejos | period | 1 | 1 | litigant | affirms |

## 17. What they opposed to it

The word that a speaker puts in place of a denied name.

```sql
SELECT group_code,contrast,voice AS named_by,COALESCE(speaker,'not recorded') AS speaker,COUNT(*) AS n,COUNT(DISTINCT source_id) AS sources
FROM v_group_claims
WHERE contrast IS NOT NULL
GROUP BY 1,2,3,4
ORDER BY n DESC,1,2,3,4
```

11 rows. First five:

| group_code | contrast | named_by | speaker | n | sources |
|---|---|---|---|---|---|
| COM.BAD_BLOOD | sin rraza ni mácula | period | litigant | 2 | 1 |
| COM.BAD_BLOOD | cristiano viejo | period | self | 1 | 1 |
| COM.BAD_BLOOD | de los labradores más limpios | period | self | 1 | 1 |
| DIS.COMUNERO | servidores de su magestad | period | family | 1 | 1 |
| HEA.LEPROSY | no seyendo ansy | period | physician | 1 | 1 |

## 18. Who testified, and in whose name

`not named in the report` means that somebody looked. An empty name is still to be looked for.

```sql
SELECT speaker,speaker_name IS NULL AS name_missing,COUNT(*) AS claims,COUNT(DISTINCT about_id) AS about_people,COUNT(DISTINCT source_id) AS sources
FROM v_testimony
WHERE standing=1
GROUP BY 1,2
ORDER BY claims DESC
```

39 rows. First five:

| speaker | name_missing | claims | about_people | sources |
|---|---|---|---|---|
| judge | 1 | 3338 | 1894 | 1332 |
| self | 1 | 1915 | 713 | 329 |
| researcher | 1 | 1795 | 1477 | 552 |
| administration | 1 | 1054 | 752 | 292 |
| not_recorded | 1 | 958 | 886 | 504 |

## 19. What people say of themselves, and whether they were free to speak

`coercion` empty means that nobody noted it, not that the person spoke freely.

```sql
SELECT date_text,coercion,predicate,words,source_id
FROM v_testimony
WHERE speaker='self' AND coercion IS NOT NULL AND words IS NOT NULL AND predicate='testimony'
ORDER BY date_text IS NULL,date_text,claim_id
```

149 rows. First five:

| date_text | coercion | predicate | words | source_id |
|---|---|---|---|---|
| 1527-05-16 | prisoner | testimony | no dara fee de la noche que le piden | F-ce1b504287f8 |
| 1556 | prisoner | testimony | abia sido a su ynstançia e siendo muchas bezes | F-4be17fff1090 |
| 1561-06-21 | prisoner | testimony | dixo que de todo el mundo y que no conoçio padre ni madre | F-01e326349119 |
| 1561-06-21 | prisoner | testimony | que a estado en Portogal | F-01e326349119 |
| 1564-05-17 | prisoner | testimony | por quitalle los din(er)os | F-01e326349119 |

## 20. Measures that touched a group

`reality = ordered`: it was ordered, not that it was done. `place_role` says if the place is where it was decided or where it applied. `named_by` says whose word the name is in that event.

```sql
SELECT e.date_text,e.type,e.reality,g.named_by,e.place,e.place_role,e.title_es,e.source_id
FROM events e JOIN event_groups g ON g.event_id=e.id AND g.group_code='COM.GITANO'
WHERE e.type IN('RULE','MEASURE') AND e.standing=1 AND e.date_from<='1783-12-31'
ORDER BY e.sort_date,e.id
```

45 rows. First five:

| date_text | type | reality | named_by | place | place_role | title_es | source_id |
|---|---|---|---|---|---|---|---|
| 1497-09~ | MEASURE | alleged | period | Tordesillas (Valladolid) | happened | El corregidor de Tordesillas prende a egipcianos por una acusación que ellos llaman falsa y les saca dinero | F-74cfa725c060 |
| 1498~ | MEASURE | established | period | Alcalá de Guadaíra (Sevilla) | happened | Toman ropas y objetos a un conde de egipcianos en Alcalá de Guadaíra por sospecha de robo | F-006db515f91e |
| 1499-03-04 | RULE | established | ours | Madrid | decided | Pragmática de los Reyes Católicos contra los egipcianos que andan por el reino | F-943858bc96b9 |
| 1499-09-27 | RULE | established | ours |  |  | Sobrecarta de la pragmática contra los egipcianos | F-2aab982ad263 |
| 1509? | RULE | ordered | ours |  |  | La Corona manda prender a los egipcianos de dieciocho a sesenta años y entregarlos dos años a las galeras | F-d9191e90e2d1 |

## 21. What they did, and by what means

`from_text`: the text itself states the effect. An empty `mechanism` means none of the codes, or not known.

```sql
SELECT CASE WHEN g.named_by LIKE 'period%' THEN 'period' ELSE 'others' END AS named_by,i.domain,i.direction,i.mechanism,COUNT(DISTINCT e.id) AS events,COUNT(DISTINCT CASE WHEN i.basis='text' THEN e.id END) AS from_text
FROM event_impacts i JOIN events e ON e.id=i.event_id AND e.standing=1 JOIN event_groups g ON g.event_id=e.id AND g.group_code='COM.GITANO'
WHERE COALESCE(i.group_code,'COM.GITANO')='COM.GITANO'
GROUP BY 1,2,3,4
ORDER BY events DESC,1,2,3,4
```

40 rows. First five:

| named_by | domain | direction | mechanism | events | from_text |
|---|---|---|---|---|---|
| others | liberty | worsens | force_labour | 8 | 5 |
| others | liberty | worsens | confine | 7 | 4 |
| others | residence | worsens | relocate | 7 | 4 |
| period | liberty | eases | exempt | 7 | 7 |
| period | liberty | worsens | confine | 7 | 5 |

## 22. A petition and the answer to it

Links between events are claims. No link means that nobody has recorded one.

```sql
SELECT e.date_text,e.title_es AS first,r.predicate AS link,a.date_text AS later_date,a.title_es AS later,r.basis,r.speaker
FROM claims r JOIN events e ON e.id=r.object JOIN events a ON a.id=r.subject JOIN event_groups g ON g.event_id=e.id AND g.group_code='COM.VAQUEIRO'
WHERE r.predicate IN('responds_to','carries_out','revokes','contradicts','follows') AND r.standing=1
ORDER BY e.sort_date,a.sort_date,a.id
```

17 rows. First five:

| date_text | first | link | later_date | later | basis | speaker |
|---|---|---|---|---|---|---|
| ..1513-09 | Cuadrillas armadas roban y apalean a vaqueros y labradores del occidente de Asturias | responds_to | 1513-09-11? | La reina Juana toma bajo su amparo a los vaqueros y labradores del occidente de Asturias |  |  |
| 1527-02-17 | Otros vaqueros ratifican en Navelgas el poder contra el conde de Luna | contradicts | 1527-01-24 | Final del poder de los vaqueros, según la segunda lectura |  |  |
| 1527-04-15 | Juan del Otero demanda al conde de Luna por sí y por los demás vaqueros | responds_to | 1527 | El conde de Luna dice que los vaqueros viven «a manera de los de Hegipto» y defraudan alcabalas |  |  |
| 1527-06-21 | Fallo mixto de Cangas: el conde arrienda los puertos y los vaqueros entran por la tarifa antigua | revokes | 1555-03-08 | La Chancillería absuelve al conde de Luna e impone silencio perpetuo a los vaqueros |  |  |
| 1527 | El conde de Luna dice que los vaqueros viven «a manera de los de Hegipto» y defraudan alcabalas | responds_to | 1527 | Los vaqueros responden que son hijos de vecinos y pagan alcabalas y diezmos |  |  |

## 23. How large an event was, and who says so

From the lowest to the highest figure. Never the number of people named here.

```sql
SELECT e.date_text,e.title_es,z.aspect,z.unit,z.reach,z.lowest,z.highest,z.state,z.sources
FROM v_event_size_range z JOIN events e ON e.id=z.event_id
WHERE z.state<>'no_figure' AND z.unit IN('person','household')
ORDER BY z.highest DESC,e.id,z.aspect
```

336 rows. First five:

| date_text | title_es | aspect | unit | reach | lowest | highest | state | sources |
|---|---|---|---|---|---|---|---|---|
| 1549 | Coringa mantiene el baile y anuncia que un viento echará a los cristianos al mar | group_that_was_mentioned | person | documented | 20000.0 | 20000.0 | size_of_a_group_in_it | 1 |
| 1506-08-04 | Los vecinos que se quedaron en Santo Domingo de la Calzada eligen sus propios alcaldes | group_that_was_author | person | documented | 5000.0 | 5000.0 | size_of_a_group_in_it | 1 |
| 1506 | El corregidor y los regidores huyen de la peste y dejan sin gobierno Santo Domingo de la Calzada | group_that_was_affected | person | documented | 5000.0 | 5000.0 | size_of_a_group_in_it | 1 |
| 1600-01-20 | Los indios de Pelantaro asaltan Osorno | group_that_was_author | person | documented | 4000.0 | 5000.0 | size_of_a_group_in_it | 1 |
| 1506-10-05 | El Consejo pide informe sobre la elección hecha en Santo Domingo de la Calzada durante la peste | group_that_was_petitioner | person | documented | 5000.0 | 5000.0 | size_of_a_group_in_it | 1 |

## 24. Events whose sources disagree

Every version, side by side.

```sql
SELECT title_es,attribute,value,source_id,status,speaker
FROM v_event_versions
WHERE event_id IN(SELECT id
FROM events
WHERE date_disputed=1 OR place_disputed=1 OR reality='versions_differ')
ORDER BY event_id,attribute,claim_id
```

62 rows. First five:

| title_es | attribute | value | source_id | status | speaker |
|---|---|---|---|---|---|
| La Audiencia de Valladolid busca a Bernabea Moreno Ortega por moneda falsa | occurred_at | Valladolid (decided) | F-16e297288dc6 | current | not_recorded |
| La Audiencia de Valladolid busca a Bernabea Moreno Ortega por moneda falsa | occurred_at | Valladolid-Audiencia (decided) | F-16e297288dc6 | current | not_recorded |
| La Audiencia de Valladolid busca a Bernabea Moreno Ortega por moneda falsa | occurred_on | 1906-08-28 | F-16e297288dc6 | current | not_recorded |
| La Audiencia de Valladolid busca a Bernabea Moreno Ortega por moneda falsa | occurred_on | 1906-09-12 | F-16e297288dc6 | current | not_recorded |
| La Audiencia de Valladolid busca a Bernabea Moreno Ortega por moneda falsa | reality_is | established | F-16e297288dc6 | current | not_recorded |

## 25. Punishments, by sex and state

Who was whipped, banished or sent to the galleys. `state` tells an order from what was done. `derived` rows were taken by a program from sentences already entered. **It is a floor, not a total**: about half of the people entered as convicted have no punishment here, because the sentence is told only in the text of the event. The next query counts them.

```sql
SELECT code,detail AS state,COALESCE(sex,'not recorded') AS sex,COUNT(DISTINCT who_id) AS people,COUNT(DISTINCT source_id) AS sources,SUM(derived) AS derived
FROM cases
WHERE measure='penalty' AND standing=1
GROUP BY 1,2,3
ORDER BY people DESC,1,2,3
```

64 rows. First five:

| code | state | sex | people | sources | derived |
|---|---|---|---|---|---|
| galleys | ordered | male | 63 | 34 | 65 |
| banishment | ordered | male | 30 | 26 | 30 |
| fine | ordered | male | 22 | 14 | 22 |
| public_shame | ordered | male | 20 | 4 | 20 |
| death | ordered | male | 18 | 12 | 18 |

## 26. Convicted, and with no punishment recorded

What the previous query leaves out. The sentence may be in the description of the event.

```sql
SELECT COALESCE(p.sex,'not recorded') AS sex,COUNT(DISTINCT p.id) AS convicted,COUNT(DISTINCT CASE WHEN p.id NOT IN(SELECT x.subject
FROM penalties y JOIN claims x ON x.id=y.claim_id) THEN p.id END) AS with_no_punishment_here
FROM claims c JOIN persons p ON p.id=c.subject
WHERE c.predicate='takes_part_in' AND c.value='convicted' AND c.standing=1
GROUP BY 1
ORDER BY convicted DESC
```

2 rows.

| sex | convicted | with_no_punishment_here |
|---|---|---|
| male | 158 | 46 |
| female | 59 | 34 |

## 27. Punishments, by the papers that tell them and by period

`papers_of` is the archive series, not the court: the papers of a high court also tell the sentences of a village judge. `office_known` counts the rows where somebody says who decided.

```sql
SELECT papers_of,substr(date_from,1,2)||'00s' AS century,code,COUNT(DISTINCT who_id) AS people,COUNT(DISTINCT source_id) AS sources,SUM(office IS NOT NULL) AS office_known
FROM cases
WHERE measure='penalty' AND standing=1
GROUP BY 1,2,3
ORDER BY people DESC,1,2,3
```

124 rows. First five:

| papers_of | century | code | people | sources | office_known |
|---|---|---|---|---|---|
| AGS, CCA |  | galleys | 36 | 25 | 0 |
| AGS, CCA | 1500s | galleys | 16 | 2 | 15 |
| AGS, CCA | 1500s | public_shame | 15 | 1 | 15 |
| ARCHV, Registro de Ejecutorias | 1600s | fine | 10 | 1 | 0 |
| AGS, CCA | 1600s | galleys | 9 | 4 | 0 |

## 28. Punishments, by who decided

`stated`: the source says who decided. `judge_in_the_case`: whoever judged the event of the sentence. `judge_of_the_case_we_matched`: the sentence names no event, and we took the only case of that person in that document whose dates allow it. Sentences with no office are left out.

```sql
SELECT office,office_basis,code,COUNT(DISTINCT who_id) AS people,COUNT(DISTINCT source_id) AS sources
FROM cases
WHERE measure='penalty' AND standing=1 AND office IS NOT NULL
GROUP BY 1,2,3
ORDER BY people DESC,1,3
```

7 rows. First five:

| office | office_basis | code | people | sources |
|---|---|---|---|---|
| Diego Fernández | judge_of_the_case_we_matched | galleys | 15 | 1 |
| Diego Fernández | judge_of_the_case_we_matched | public_shame | 15 | 1 |
| Galarza | judge_of_the_case_we_matched | costs | 1 | 1 |
| Galarza | judge_of_the_case_we_matched | other | 1 | 1 |
| García Girón | judge_of_the_case_we_matched | flogging | 1 | 1 |

## 29. Offences, by sex

Most rows come from the wanted notices of one gazette, so this is mainly a picture of that gazette.

```sql
SELECT code,COALESCE(sex,'not recorded') AS sex,COUNT(DISTINCT who_id) AS people,COUNT(DISTINCT source_id) AS sources,SUM(derived) AS taken_by_a_program
FROM cases
WHERE measure='offence' AND standing=1
GROUP BY 1,2
ORDER BY people DESC,1,2
```

90 rows. First five:

| code | sex | people | sources | taken_by_a_program |
|---|---|---|---|---|
| robbery | male | 372 | 268 | 385 |
| theft | male | 358 | 293 | 378 |
| wounding | male | 162 | 147 | 166 |
| theft | female | 157 | 123 | 176 |
| homicide | male | 141 | 87 | 79 |

## 30. Harms, and who says so

Counts only. Keep `speaker` and `modality` in view: they tell a complaint from a ruling.

```sql
SELECT code,COALESCE(sex,'not recorded') AS sex,speaker,modality,COUNT(DISTINCT who_id) AS people,COUNT(DISTINCT source_id) AS sources
FROM cases
WHERE measure='harm' AND standing=1
GROUP BY 1,2,3,4
ORDER BY people DESC,1,2,3,4
```

242 rows. First five:

| code | sex | speaker | modality | people | sources |
|---|---|---|---|---|---|
| dispossession | male | not_recorded | recorded | 48 | 36 |
| blows | male | not_recorded | recorded | 44 | 36 |
| killing | male | not_recorded | recorded | 28 | 29 |
| enslavement | female | not_recorded | recorded | 25 | 13 |
| enslavement | not recorded | not_recorded | recorded | 21 | 10 |

## 31. Sums by kind, inside one system

Never add across `system`, `unit` or `per`. Rival statements of one sum are rival rows.

```sql
SELECT kind,direction,system,unit,per,COUNT(*) AS entries,COUNT(DISTINCT source_id) AS sources,MIN(quantity_min) AS lowest,MAX(quantity_max) AS highest
FROM v_money
WHERE standing=1 AND part=0 AND system IS NOT NULL
GROUP BY 1,2,3,4,5
ORDER BY entries DESC,1,2,3,4,5
```

182 rows. First five:

| kind | direction | system | unit | per | entries | sources | lowest | highest |
|---|---|---|---|---|---|---|---|---|
| wage | in | CAS | maravedi | day | 182 | 6 | 10.0 | 272.0 |
| wage | in | CAS | maravedi |  | 111 | 30 | 42.5 | 136000.0 |
| wage | in | NAP | ducado |  | 80 | 2 | 3.0 | 500.0 |
| price | in | NAP | ducado |  | 45 | 1 | 3.0 | 8222.0 |
| fine | out | CAS | maravedi |  | 43 | 28 | 500.0 | 1125000.0 |

## 32. Trades of women and of men

`code` is our sorting of the wording of each source, made by rules (`basis`). One person can have several.

```sql
SELECT t.code,COALESCE(p.sex,'not recorded') AS sex,COUNT(DISTINCT p.id) AS people,COUNT(DISTINCT c.source_id) AS sources,COUNT(DISTINCT c.value) AS wordings
FROM claim_trades t JOIN claims c ON c.id=t.claim_id AND c.standing=1 JOIN persons p ON p.id=c.subject
GROUP BY 1,2
ORDER BY people DESC,1,2
```

65 rows. First five:

| code | sex | people | sources | wordings |
|---|---|---|---|---|
| hardware_seller | male | 1244 | 1088 | 174 |
| street_seller | male | 428 | 379 | 90 |
| hardware_seller | female | 371 | 307 | 53 |
| judge_or_official | male | 294 | 190 | 248 |
| soldier | male | 197 | 81 | 88 |

## 33. Wages by the day, by sex

`sex` is that of the person, of the crew, or of the part of a mixed crew that the sum pays. `not recorded` means that the account does not say it: never read it as men. Two wages can be compared only when both pay one person: `one_person` = 0 is a sum for a crew, or one that does not say for how many. A boy counts as male: look at `term` in the claims before you speak of men.

```sql
SELECT who_kind,COALESCE(sex,'not recorded') AS sex,CASE WHEN each=1 OR for_how_many=1 OR who_kind='person' AND for_how_many IS NULL THEN 1 ELSE 0 END AS one_person,system,unit,COUNT(*) AS entries,MIN(quantity_min) AS lowest,MAX(quantity_max) AS highest,COUNT(DISTINCT source_id) AS sources
FROM v_money
WHERE kind='wage' AND per='day' AND standing=1
GROUP BY 1,2,3,4,5
ORDER BY entries DESC,1,2,3,4,5
```

28 rows. First five:

| who_kind | sex | one_person | system | unit | entries | lowest | highest | sources |
|---|---|---|---|---|---|---|---|---|
| person | male | 1 | CAS | maravedi | 127 | 20.0 | 272.0 | 5 |
| collective | not recorded | 1 | CAS | maravedi | 26 | 17.0 | 136.0 | 2 |
| collective | male | 1 | CAS | maravedi | 16 | 17.0 | 136.0 | 2 |
| collective | female | 1 | CAS | maravedi | 6 | 10.0 | 17.0 | 1 |
| collective | not recorded | 0 | CAS | maravedi | 5 | 17.0 | 68.0 | 2 |

## 34. Stays in convents, hospitals, prisons and refuges

`only_ordered`: sent there, with no record that they arrived.

```sql
SELECT k.type AS institution,c.value AS capacity,COALESCE(p.sex,'not recorded') AS sex,COUNT(DISTINCT p.id) AS people,COUNT(DISTINCT c.source_id) AS sources,COUNT(DISTINCT CASE WHEN c.modality='ordered' THEN p.id END) AS only_ordered
FROM claims c JOIN collectives k ON k.id=c.object JOIN persons p ON p.id=c.subject
WHERE c.predicate='stays_in' AND c.standing=1
GROUP BY 1,2,3
ORDER BY people DESC,1,2,3
```

35 rows. First five:

| institution | capacity | sex | people | sources | only_ordered |
|---|---|---|---|---|---|
| prison | prisoner | male | 136 | 82 | 0 |
| prison | prisoner | female | 75 | 53 | 0 |
| hospital | patient | male | 31 | 7 | 0 |
| galley | forced | male | 17 | 14 | 1 |
| convent | professed | female | 8 | 7 | 0 |

## 35. Ties that are not kinship

Being accused in one case, or in one prison, is not a tie.

```sql
SELECT predicate,tie_kind,COUNT(DISTINCT MIN(subject,object)||MAX(subject,object)) AS pairs,COUNT(DISTINCT source_id) AS sources
FROM v_ties
WHERE standing=1 AND predicate IN('tied_to','partner_of','lives_with','travels_with','business_partner_of','master_of','employer_of','teacher_of','guardian_of','accuses')
GROUP BY 1,2
ORDER BY pairs DESC,1,2
```

22 rows. First five:

| predicate | tie_kind | pairs | sources |
|---|---|---|---|
| travels_with |  | 407 | 302 |
| accuses |  | 222 | 135 |
| master_of |  | 213 | 130 |
| employer_of |  | 208 | 90 |
| partner_of |  | 126 | 76 |

## 36. Women and men who carry one name, compared

Compare inside one `area`: we read different papers in each. `people_with_the_name` is the denominator and `sources_on_them` is how much we read. Fewer women in the papers does not mean that fewer were affected.

```sql
SELECT area,named_by,measure,code,sex,people_named_here,people_with_the_name,sources_on_them
FROM v_by_sex_and_group
WHERE group_code='OCC.QUINCALLERO' AND measure='offence' AND code IN('theft','robbery','wounding')
ORDER BY area,named_by,code,sex
```

14 rows. First five:

| area | named_by | measure | code | sex | people_named_here | people_with_the_name | sources_on_them |
|---|---|---|---|---|---|---|---|
| casos-dificiles | period | offence | robbery | male | 4 | 15 | 44 |
| casos-dificiles | period | offence | theft | female | 1 | 8 | 19 |
| casos-dificiles | period | offence | theft | male | 3 | 15 | 44 |
| gaceta | period | offence | robbery | female | 31 | 318 | 283 |
| gaceta | period | offence | robbery | male | 219 | 1054 | 948 |

## 37. Charges that may be gendered

One series of papers at a time: of all the women, and all the men, whom it accuses here, how many of this charge, and who words it. `all_accused_of_this_sex` counts everybody accused or convicted there; for `of_them_charge_not_recorded` nobody has entered which charge it was, so every `people` is a floor. **Not a rate of the court**: these are the people we chose to read about.

```sql
WITH o AS (SELECT *
FROM cases
WHERE measure='offence' AND standing=1 AND who_kind='person'),pa AS (SELECT id,CASE WHEN instr(shelfmark,',')>0 THEN trim(substr(shelfmark,1,instr(shelfmark,',')+COALESCE(NULLIF(instr(substr(shelfmark,instr(shelfmark,',')+1),','),0),length(shelfmark))-1)) ELSE COALESCE(shelfmark,title) END AS papers_of
FROM sources),acc AS (SELECT papers_of,sex,who_id
FROM o UNION SELECT pa.papers_of,COALESCE(p.sex,'not recorded'),c.subject
FROM claims c JOIN persons p ON p.id=c.subject JOIN pa ON pa.id=c.source_id
WHERE c.predicate='takes_part_in' AND c.value IN('accused','convicted') AND c.standing=1 AND COALESCE(c.stance,'')<>'denies'),den AS (SELECT papers_of,sex,COUNT(*) AS n,SUM(NOT EXISTS(SELECT 1
FROM o
WHERE o.who_id=acc.who_id AND o.papers_of IS acc.papers_of)) AS nc
FROM acc
GROUP BY 1,2) SELECT o.papers_of,o.code,o.sex,COUNT(DISTINCT o.who_id) AS people,den.n AS all_accused_of_this_sex,den.nc AS of_them_charge_not_recorded,GROUP_CONCAT(DISTINCT o.voice||': '||COALESCE(o.speaker,'nobody')) AS who_says_it,SUM(o.derived) AS taken_by_a_program
FROM o JOIN den ON den.papers_of IS o.papers_of AND den.sex=o.sex
WHERE o.code IN('sorcery','witchcraft','false_sanctity','sodomy','bigamy','concubinage','adultery','prostitution','procuring','cross_dressing','infanticide','abortion','estupro','sexual_force','sexual_touching','solicitation')
GROUP BY 1,2,3
ORDER BY 2,1,3
```

38 rows. First five:

| papers_of | code | sex | people | all_accused_of_this_sex | of_them_charge_not_recorded | who_says_it | taken_by_a_program |
|---|---|---|---|---|---|---|---|
| AGS, CCA | abortion | female | 1 | 12 | 1 | not_recorded: nobody | 0 |
| AGS, CCA | abortion | male | 1 | 124 | 7 | not_recorded: nobody | 0 |
| AGS, CCA | adultery | male | 1 | 124 | 7 | not_recorded: nobody | 0 |
| Tamara Somoza y Sofía Membrado, «Las judías de Castilla en la baja Edad Media», Autoctonía 8/1 (2024) | adultery | female | 1 | 1 | 0 | not_recorded: nobody | 0 |
| AGS, RGS | bigamy | male | 1 | 53 | 22 | period: complainant,period: litigant | 1 |

## 38. Inside one community: who is charged, punished, harmed or paid

Women and men with one name, one reading area at a time, each with its denominator, the papers behind it and who words the charges and the harms.

```sql
WITH g AS (SELECT DISTINCT who_id,CASE WHEN voice LIKE 'period%' THEN 'period' WHEN voice='not_recorded' THEN voice ELSE 'ours_or_modern' END AS named_by
FROM v_group_claims
WHERE group_code='COM.XUETA' AND stance='affirms' AND standing=1 AND who_kind='person'),a AS (SELECT g.*,COALESCE(p.sex,'not recorded') AS sex,(SELECT MIN(rtrim(rtrim(r.batch,'0123456789'),'-'))
FROM records r
WHERE r.person_id=p.id) AS area
FROM g JOIN persons p ON p.id=g.who_id) SELECT area,named_by,sex,(SELECT COUNT(DISTINCT c.source_id)
FROM claims c
WHERE c.standing=1 AND c.subject IN(SELECT b.who_id
FROM a b
WHERE b.area IS a.area AND b.named_by=a.named_by AND b.sex=a.sex)) AS sources,(SELECT GROUP_CONCAT(DISTINCT s.measure||' by '||COALESCE(s.speaker,'not recorded'))
FROM cases s
WHERE s.standing=1 AND s.measure IN('offence','harm') AND s.who_id IN(SELECT b.who_id
FROM a b
WHERE b.area IS a.area AND b.named_by=a.named_by AND b.sex=a.sex)) AS charges_and_harms_said_by,COUNT(DISTINCT who_id) AS with_the_name,COUNT(DISTINCT CASE WHEN who_id IN(SELECT who_id
FROM cases
WHERE measure='offence' AND standing=1) THEN who_id END) AS charged,COUNT(DISTINCT CASE WHEN who_id IN(SELECT who_id
FROM cases
WHERE measure='penalty' AND standing=1) THEN who_id END) AS punished,COUNT(DISTINCT CASE WHEN who_id IN(SELECT who_id
FROM cases
WHERE measure='harm' AND code<>'harm_not_stated' AND standing=1) THEN who_id END) AS harm_stated,COUNT(DISTINCT CASE WHEN who_id IN(SELECT who_id
FROM v_money
WHERE standing=1) THEN who_id END) AS with_money
FROM a
GROUP BY 1,2,3
ORDER BY 1,2,3
```

22 rows. First five:

| area | named_by | sex | sources | charges_and_harms_said_by | with_the_name | charged | punished | harm_stated | with_money |
|---|---|---|---|---|---|---|---|---|---|
| casos-dificiles | ours_or_modern | female | 5 |  | 1 | 0 | 0 | 0 | 0 |
| casos-dificiles | ours_or_modern | male | 14 |  | 3 | 0 | 0 | 0 | 2 |
| casos-dificiles | period | female | 1 |  | 1 | 0 | 0 | 0 | 0 |
| casos-dificiles | period | male | 19 | offence by not recorded,offence by self | 2 | 1 | 1 | 0 | 1 |
| chuetas-cartas | ours_or_modern | female | 41 | offence by not recorded,offence by inquisition,harm by not_recorded,offence by witness,offence by complainant,… | 18 | 16 | 2 | 1 | 5 |

## 39. Belonging: who gives the name to women and to men

`all_of_this_sex` is everybody of that sex of whom somebody says something about that name. `stance_supplied` rows were read as "affirms" by the program.

```sql
WITH g AS (SELECT v.*,COALESCE(p.sex,'not recorded') AS sex
FROM v_group_claims v JOIN persons p ON p.id=v.who_id
WHERE v.standing=1),t AS (SELECT group_code,sex,COUNT(DISTINCT who_id) AS n
FROM g
GROUP BY 1,2) SELECT group_code,sex,voice,speaker,stance,COUNT(DISTINCT who_id) AS people,t.n AS all_of_this_sex,COUNT(DISTINCT source_id) AS sources,SUM(COALESCE(assumed LIKE '%stance%',0)) AS stance_supplied
FROM g JOIN t USING(group_code,sex)
WHERE group_code IN('COM.XUETA','REL.MORISCO','COM.GITANO','REL.CONVERSO','COM.AGOTE')
GROUP BY 1,2,3,4,5
ORDER BY 1,2,6 DESC,3,4,5
```

157 rows. First five:

| group_code | sex | voice | speaker | stance | people | all_of_this_sex | sources | stance_supplied |
|---|---|---|---|---|---|---|---|---|
| COM.AGOTE | female | modern | cataloguer | affirms | 4 | 20 | 4 | 4 |
| COM.AGOTE | female | modern | scholar | affirms | 4 | 20 | 4 | 4 |
| COM.AGOTE | female | ours | researcher | doubts | 4 | 20 | 3 | 0 |
| COM.AGOTE | female | period_as_reported | neighbour | affirms | 3 | 20 | 3 | 3 |
| COM.AGOTE | female | period | clergy | affirms | 2 | 20 | 2 | 2 |

## 40. Belonging: does the child of a named mother, or a named father, carry the name?

Pairs recorded here. It is not a rule of descent: the pairs are few. `named_by` says whose word the name of the parent is, and `child_has_it_from_the_period` counts only children whom somebody of the time calls so. `other_parent_too`: the other parent has the name as well, so the pair says nothing about which of the two passes it on.

```sql
WITH nm AS MATERIALIZED (SELECT who_id AS subject,group_code AS value,MAX(voice LIKE 'period%') AS of_the_time
FROM v_group_claims
WHERE stance='affirms' AND standing=1 AND who_kind='person'
GROUP BY 1,2),pr AS (SELECT nm.value AS group_code,c.predicate,CASE WHEN nm.of_the_time THEN 'period' ELSE 'others' END AS named_by,c.subject,c.object,c.source_id,(SELECT x.of_the_time
FROM nm x
WHERE x.subject=c.object AND x.value=nm.value) AS kid,EXISTS(SELECT 1
FROM claims d JOIN nm y ON y.subject=d.subject AND y.value=nm.value
WHERE d.object=c.object AND d.predicate IN('father_of','mother_of') AND d.predicate<>c.predicate AND d.standing=1) AS both_
FROM claims c JOIN nm ON nm.subject=c.subject
WHERE c.predicate IN('father_of','mother_of') AND c.standing=1 AND c.object IS NOT NULL) SELECT group_code,predicate,named_by,COUNT(DISTINCT subject||object) AS pairs,COUNT(DISTINCT CASE WHEN kid IS NOT NULL THEN subject||object END) AS child_has_it_too,COUNT(DISTINCT CASE WHEN kid=1 THEN subject||object END) AS child_has_it_from_the_period,COUNT(DISTINCT CASE WHEN both_ THEN subject||object END) AS other_parent_too,COUNT(DISTINCT source_id) AS sources
FROM pr
GROUP BY 1,2,3 HAVING pairs>=5
ORDER BY 1,2,3
```

45 rows. First five:

| group_code | predicate | named_by | pairs | child_has_it_too | child_has_it_from_the_period | other_parent_too | sources |
|---|---|---|---|---|---|---|---|
| COM.AGOTE | father_of | others | 7 | 3 | 0 | 0 | 5 |
| COM.AGOTE | father_of | period | 8 | 0 | 0 | 7 | 6 |
| COM.AGOTE | mother_of | period | 7 | 0 | 0 | 7 | 5 |
| COM.GITANO | father_of | others | 10 | 0 | 0 | 6 | 5 |
| COM.GITANO | father_of | period | 10 | 8 | 8 | 8 | 8 |

## 41. Kin who do not carry the name

Wives, mothers and children known through somebody else. It does not say that the name was theirs.

```sql
SELECT group_code,named_by,predicate,COALESCE(sex,'not recorded') AS sex,COUNT(DISTINCT kin_id) AS kin,COUNT(DISTINCT source_id) AS sources
FROM v_kin_without_the_name
GROUP BY 1,2,3,4
ORDER BY kin DESC,1,2,3,4
```

707 rows. First five:

| group_code | named_by | predicate | sex | kin | sources |
|---|---|---|---|---|---|
| OCC.QUINCALLERO | period | father_of | male | 296 | 291 |
| OCC.QUINCALLERO | period | mother_of | female | 293 | 291 |
| MOV.ITINERANT | period | father_of | male | 156 | 154 |
| MOV.ITINERANT | period | mother_of | female | 152 | 147 |
| OCC.QUINCALLERO | period | (of) spouse_of | female | 90 | 83 |

## 42. Where somebody gives sex as the reason

`argument` is a reading by somebody, ours included. Keep it apart from what a source says.

```sql
SELECT found_in,what,COALESCE(speaker,'not_recorded') AS speaker,stance,COUNT(*) AS n,COUNT(DISTINCT source_id) AS sources
FROM v_sex_as_reason
GROUP BY 1,2,3,4
ORDER BY n DESC,1,2,3,4
```

10 rows. First five:

| found_in | what | speaker | stance | n | sources |
|---|---|---|---|---|---|
| argument | gender_reading | researcher | doubts | 4 | 4 |
| argument | gender_reading | researcher | affirms | 3 | 3 |
| claim | group | self | affirms | 3 | 1 |
| argument | gender_reading | lawyer | affirms | 2 | 2 |
| argument | gender_reading | litigant | affirms | 2 | 2 |

## 43. A timeline beside the reading behind it

Cases by decade, with the documents read and how much was read of the series. **A rise here may be a rise in our reading**: where `issues_read` is `unknown`, no curve may be drawn as if it were history.

```sql
SELECT substr(e.date_from,1,3)||'0s' AS decade,COUNT(DISTINCT e.id) AS notices,COUNT(DISTINCT e.source_id) AS sources,COALESCE(f.id,'no search noted') AS search,COALESCE(CAST(f.units_read AS TEXT),'unknown') AS issues_read,COALESCE(CAST(f.units_total AS TEXT),'unknown') AS issues_that_exist
FROM events e JOIN sources s ON s.id=e.source_id LEFT JOIN searches f ON f.id=s.found_by
WHERE s.type='gazette' AND e.standing=1 AND e.date_from IS NOT NULL
GROUP BY 1,4
ORDER BY 1,4
```

13 rows. First five:

| decade | notices | sources | search | issues_read | issues_that_exist |
|---|---|---|---|---|---|
| 1800s | 3 | 3 | no search noted | unknown | unknown |
| 1810s | 1 | 1 | no search noted | unknown | unknown |
| 1840s | 8 | 8 | quincalleros-gaceta-madrid | unknown | unknown |
| 1850s | 1 | 1 | no search noted | unknown | unknown |
| 1850s | 80 | 78 | quincalleros-gaceta-madrid | unknown | unknown |

## 44. Texts ready for a page, in Spanish and in English

A profile needs a summary and, if there is matter for it, a life story. What is missing in one language is missing: never fill it on the page.

```sql
SELECT level,COUNT(*) AS people,SUM(summary_es IS NOT NULL) AS summary_es,SUM(summary_en IS NOT NULL) AS summary_en,SUM(life_story_es IS NOT NULL) AS life_story_es,SUM(life_story_en IS NOT NULL) AS life_story_en,SUM(translation_status='reviewed') AS reviewed
FROM persons
GROUP BY 1
ORDER BY 2 DESC
```

3 rows.

| level | people | summary_es | summary_en | life_story_es | life_story_en | reviewed |
|---|---|---|---|---|---|---|
| main | 4640 | 4606 | 0 | 416 | 0 |  |
| connected | 2787 | 1618 | 0 | 30 | 0 |  |
| background | 2417 | 1671 | 0 | 3 | 0 |  |

## 45. What has no English yet

The page must show the Spanish, marked as Spanish, where there is no English.

```sql
SELECT field,n,without_english
FROM v_untranslated
ORDER BY without_english DESC
```

19 rows. First five:

| field | n | without_english |
|---|---|---|
| persons.summary_es | 7446 | 7446 |
| events.description_es | 4416 | 4416 |
| events.title_es | 4349 | 4349 |
| claims.value: other | 2058 | 2058 |
| claims.value: occupation | 1547 | 1547 |

## 46. What was searched, and what was not found

Look here before you say that there are no documents. Empty units mean unknown.

```sql
SELECT question,where_searched,status,units_total,units_read,units_with_findings,limits
FROM searches
ORDER BY status,id
```

21 rows. First five:

| question | where_searched | status | units_total | units_read | units_with_findings | limits |
|---|---|---|---|---|---|---|
| La tesis de Porqueres sobre los matrimonios de los chuetas | Cadmus (EUI) | inaccessible |  |  |  | Acceso restringido: ni la endogamia ni sus fechas se han contrastado. Sin términos: no fue una búsqueda por pa… |
| Matrimonios de familias del oficio en varias diócesis | Registros parroquiales de Cuenca, Salamanca, Sigüenza y Granada | inaccessible |  |  |  | Sin índice en línea en las tres primeras; Granada, en FamilySearch, pide cuenta. El arco de fechas es aproxima… |
| Reproche de linaje contra los vaqueiros entre 1564 y 1720 | Ninguno: tramo sin buscar | not_searched |  |  |  | Es la laguna de la que depende la hipótesis del cambio. Candidata sin abrir: ejecutoria de 1751 (caja 3216,15)… |
| Otros nombres de los agotes en los catálogos | PARES, catálogo, y Dokuklik | partial |  |  |  | Las variantes dan 0. «Agote» es también apellido y lugar; en Dokuklik se vieron los 100 primeros de 152. El ar… |
| Agotes y crestians en los registros de la Cancillería de Aragón | PARES HTR, lote 3 (ACA) | partial |  |  |  | El índice falla en voces que sí están (leprosorum, registro 3554). Sin revisar: agotes aproximado (70), cagot … |

## 47. What the claims rest on

Most have no transcription yet.

```sql
SELECT evidence,COUNT(*) AS claims,COUNT(DISTINCT source_id) AS sources
FROM claims
WHERE standing=1
GROUP BY 1
ORDER BY claims DESC
```

6 rows. First five:

| evidence | claims | sources |
|---|---|---|
| no_transcription_yet | 43478 | 3180 |
| passage_not_judged | 7760 | 1244 |
| transcribed | 5141 | 1539 |
| quote_unverified | 3718 | 453 |
| inferred | 2604 | 791 |

## 48. Documents to read first

Those that hold up most claims without a copied word.

```sql
SELECT shelfmark,type,claims,without_words,image_claims_without_page
FROM v_to_transcribe
ORDER BY without_words DESC,source_id
```

3124 rows. First five:

| shelfmark | type | claims | without_words | image_claims_without_page |
|---|---|---|---|---|
| AGS, CCA, CED, 260 | royal_order | 545 | 424 | 14 |
| AGS, CCA, CED, 257 | register | 595 | 398 | 91 |
| AHN, CONSEJOS, 7100, Exp.38 | register | 286 | 271 | 146 |
| AHN, UNIVERSIDADES, L.744 | register | 246 | 242 | 83 |
| AHN, Inquisición, 1708, Exp.21 | case_file | 287 | 223 | 236 |

## 49. People who may be one person

A doubt, not a joining. Below 95 they stay apart.

```sql
SELECT subject,object,probability,batch
FROM claims
WHERE predicate='possibly_same' AND standing=1 AND subject<>object
ORDER BY probability DESC,id
```

438 rows. First five:

| subject | object | probability | batch |
|---|---|---|---|
| P-790f41005dcb | P-12621f8f2690 | 95.0 | medicina-01 |
| P-1551badff10d | P-9a94c5653943 | 93.0 | redes-quinquis-02 |
| P-0e105498947b | P-51856120b140 | 93.0 | redes-quinquis-02 |
| P-3ad3c5839dfc | P-39f0ec87ef85 | 93.0 | redes-quinquis-02 |
| P-d256bc2a91f5 | P-cc546f349df0 | 93.0 | redes-quinquis-02 |

## 50. A hypothesis, with what speaks for and against it

`fallen = 1`: that piece of evidence no longer stands.

```sql
SELECT h.topic,h.thesis,e.side,e.text,e.target_id,e.fallen
FROM hypotheses h JOIN hypothesis_evidence e ON e.hypothesis_id=h.id
ORDER BY h.id,e.side
```

109 rows. First five:

| topic | thesis | side | text | target_id | fallen |
|---|---|---|---|---|---|
| agotes-crestians-continuidad | Los crestians medievales, los agotes navarros y aragoneses y los cagots y capots posteriores son una misma pob… | against | No hay genealogía que una a las familias de las distintas épocas (agotes/14_costumbres_origenes.md) |  | 0 |
| agotes-crestians-continuidad | Los crestians medievales, los agotes navarros y aragoneses y los cagots y capots posteriores son una misma pob… | against | Parte de lo de Sos se conoce solo por un blog y no se ha comprobado en el texto (agotes/06_estado_cuestion.md) |  | 0 |
| agotes-crestians-continuidad | Los crestians medievales, los agotes navarros y aragoneses y los cagots y capots posteriores son una misma pob… | for | En Monzón, 1390-1391, unos «christians apartats» gascones enlazan las dos vertientes del Pirineo (agotes/06_es… | E-1e404fca9235 | 0 |
| agotes-crestians-continuidad | Los crestians medievales, los agotes navarros y aragoneses y los cagots y capots posteriores son una misma pob… | for | En Sos, la casa de San Lázaro, «el Cristiano» y la voz «agot» de 1511 aparecen en el mismo lugar con pocas déc… |  | 0 |
| agotes-crestians-continuidad | Hay dos momentos separados, y en el segundo se reutilizó un nombre o un estigma anterior para otras personas. | against | Los censos bearneses y Monzón, de 1360 a 1391, estrechan el hueco (agotes/06_estado_cuestion.md) | E-1e404fca9235 | 0 |
