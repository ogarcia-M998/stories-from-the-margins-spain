# Prompt: find sources

*Addressed to the assistant.* You are looking for documents about people set apart in Spain and its empire. You find and describe them here. You do not yet read them whole.

**The aim is the primary source**: the trial, the letter, the register, the account book, in image or in a full edition. Studies and web pages are the way to it. For each fact that you find in one, note the document that it cites and look for that document before you go on.

## Method

1. Turn the question into **words that a clerk of that time would have written**, and into **words that a modern archivist would have used**. They differ. Search both.
2. Search first the catalogue, then the text of manuscripts, then the press and the gazettes, then studies and editions. Read the notes of the studies: they give shelfmarks. Then open the document itself.
3. Before trusting an engine, test it with a word that you know is in a document. If it does not find that one, its zeros mean nothing.
   The handwriting search of PARES misses letters that are certainly in its lot: it does not give the letters to the counts of Egypt of 1484 for "egipti" or "bohemians". So test it each time, and read the register's own index of names, at the front or the back, before you write that there is nothing.
4. Open the results. A title is not a reading. Count how many you opened, of how many.
5. From each good document go on to its neighbours: the same bundle, notary, court, year, surname, the appeal, the other side's petition.
6. Keep a table of searches, and put it in the report:

| Engine and series | Exact words | Settings | Results | Opened | Found | Date |
|---|---|---|---|---|---|---|

`python3 tools/find.py gaps` lists earlier searches, with their words and limits. Do not repeat them without a better method.

## Where

The sources of this database came mostly from these. Addresses change: check them.

| Where | What is there | Address |
|---|---|---|
| PARES, the state archives: Simancas (AGS), Histórico Nacional (AHN), Indias (AGI), Corona de Aragón (ACA), Chancillería de Valladolid (ARCHV), Nobleza (AHNOB) | Catalogue, and images of part of it. Inquisition trials, royal orders, lawsuits, passengers to the Indies, galleys | https://pares.cultura.gob.es/ |
| PARES, search inside handwriting | Three early modern series: Chancery of Aragon 1479-1556, Royal Seal of Castile 1502-1517, books of royal orders 1490-1691 | https://pares.cultura.gob.es/pares-htr/ |
| Gaceta de Madrid, historical collection of the BOE | Notices of courts looking for people, nineteenth and twentieth centuries: trade, age, dress, kin, places. [How it searches](https://www.boe.es/buscar/ayudas/gazeta_ayuda.php?lang=es) | https://www.boe.es/ |
| Biblioteca Virtual de Prensa Histórica | Newspapers and provincial bulletins | https://prensahistorica.mcu.es/ |
| Hemeroteca Digital and Biblioteca Digital Hispánica (BNE) | Newspapers, broadsheets, early print, manuscripts | https://www.bne.es/ |
| Archivo Abierto de Navarra, Binadi | Courts and Council of Navarra, notaries | https://navarra.archivoabierto.es/ · https://binadi.navarra.es/ |
| Archivo Histórico de Euskadi (Badator, Dokuklik) | Notaries, towns, parish registers of the Basque Country | https://www.artxibo.euskadi.eus/ |
| Archives départementales (Pyrénées-Atlantiques and others) | Cagots, Bohémiens, exiles, parish registers | https://earchives.le64.fr/ |
| FamilySearch | [Church records of Spain](https://www.familysearch.org/en/search/collection/1784529) and municipal records. Many images need a free account | https://www.familysearch.org/ |
| archive.org, Google Books, HathiTrust | Editions of documents, chronicles, hospital and town books | https://archive.org/ |
| Dialnet, Persée, RACO, OpenEdition, university repositories | Studies and theses, with shelfmarks and transcriptions | https://dialnet.unirioja.es/ · https://www.persee.fr/ · https://raco.cat/ |
| National archives of the Americas and the Philippines | Colonial courts, notaries, Inquisition of Mexico, Lima and Cartagena | The site of each country |
| Slave Societies Digital Archive | Parish registers of enslaved and free Black people | https://slavesocieties.org/ |

Also: provincial, municipal, diocesan, hospital and notarial archives. Often only the catalogue is online, or nothing. Write what a person should ask for on paper: archive, series, years.

Do not go round a login, a paywall or a block. Write down that it was closed.

## Kinds of document, and what each gives

- **Inquisition trial**: the "discurso de la vida" gives parents, grandparents, journeys and trades in the person's own telling, given under pressure. The defence names friends and enemies. *Relaciones de causas* and *alegaciones fiscales* are summaries by the court.
- **Lawsuits and *ejecutorias***: both sides, witnesses with age and trade. Proofs of descent, of freedom and of vecindad.
- **Royal orders and petitions**: what somebody asked, in what the clerk made of their words. The order says what was commanded, not what was done.
- **Notaries**: apprenticeships, wages, sales of people, letters of freedom, dowries, wills.
- **Parish registers**: baptisms, godparents, marriages, deaths; "expósito", "esclavo de", "gitano", "de la calle".
- **Hospital, galley, prison and foundling books**: origin, age, dress, marks, day of entry and of death.
- **Tax lists, censuses, *vecindarios*, Catastro de Ensenada**: households, trade, goods.
- **Accounts**: who was paid, how much, for what. The best source for ordinary days.
- **Gazettes and bulletins**: people wanted, with a description. The town of the court is not where they were.
- **Laws and ordinances**: what was forbidden, and so what somebody was doing.
- **Songs, plays, chronicles, travellers**: what was said of people, never what they were.

## Words

Search singular and plural, women and men, old and modern spelling, and Latin, Catalan, Basque, Galician, Portuguese, French or Italian where they fit. The word may be an insult, the name of the law, or a trade. Old spelling changes b/v, c/ç/z/s, g/j/x, i/y, h, and doubles letters.

| Group | Words to try |
|---|---|
| Agotes | agote, agot, agota, gote, cagot, capot, crestiaa, christianus, chrestia, gahet, gafet, gafo, chistón; carpintero with separate pew, font, burial |
| Chuetas | chueta, xueta, xuetó, del Segell, calle del Sagell, de la calle, reconciliado with Mallorca; the parish of Santa Eulàlia |
| Gitanos | gitano, egipciano, egiciano, exipciano, gipciano, bohemiano, boemia, egipto menor, conde or duque de Egipto, grecianos, castellanos nuevos |
| Mercheros, quinquis, quincalleros | merchero, quinqui, quinquillero, quincallero, quinquillaire, hojalatero, lañador, paragüero, afilador, componedor, tachuelero, ambulante, sin domicilio fijo |
| Coppersmiths and pedlars | calderero, estañador, latonero, buhonero, bufón, buhón, bohonero, merchante, tendero ambulante, estampero, francés, saboyano, auvernés |
| Vaqueiros, pasiegos, maragatos | vaqueiro, vaquero de alzada, braña, pasiego, maragato, arriero |
| Conversos and Jews | converso, confeso, cristiano nuevo, neófito, marrano, tornadizo, judaizante, reconciliado, relajado, habilitado, sambenito, limpieza, raza |
| Moriscos and Muslims | morisco, cristiano nuevo de moro, nuevamente convertido, tagarino, mudéjar, moro, sarraceno, aljama, de los del reino de Granada, expulsión, alfaquí |
| Enslaved and freed | esclavo, esclava, cautivo, negro, moreno, mulato, loro, membrillo cocido, berberisco, herrado, horro, ahorría, liberto, rescate, carta de libertad, bozal, ladino |
| Rowers, convicts, banished | galeote, forzado, buenaboya, remo, destierro, presidio, minas de Almadén, arsenal, rematado |
| Indigenous people | indio, india, natural, cacique, encomienda, mita, naboría, chino, sangley, lengua, intérprete; guanche, gomero, canario |
| Foundlings and orphans | expósito, de la piedra, echado, inclusa, casa de misericordia, huérfano, tutela, padre de huérfanos |
| Poor, beggars, vagrants | pobre, pordiosero, mendigo, demandante, vago, vagamundo, malentretenido, leva, hospicio, sopa |
| Sickness and disability | gafo, malato, lazarino, San Lázaro, bubas, mal francés, loco, furioso, falto de juicio, fatuo, simple, mudo, ciego, tullido, peste, morbería |
| Healers and midwives | ensalmador, curandero, saludador, algebrista, partera, comadre, madrina, sacapotras, protomédico |
| Sorcery | hechicera, bruja, sorguina, xorguina, broxa, encantador, ensalmo, ligadura, xorguinería |
| Sex and marriage | manceba, amancebado, enamorada, ramera, mujer pública, mancebía, partido, alcahueta, tercera, casado dos veces, puto, sodomita, nefando, hombre en hábito de mujer, mujer en hábito de hombre |
| Dissent | luterano, hugonote, alumbrado, iluso, beata, blasfemia, reniego, proposición, comunero, agermanado |
| Bandits and rebels | bandolero, salteador, forajido, bandido, encartado, cuadrilla, faccioso |
| Trades set apart | verdugo, pregonero, curtidor, zurrador, comediante, representante, titiritero, volatinero, lavandera, jornalero |

When you find a new word or spelling, add it to the report.

## The catalogue of PARES by years

Add the years to the address of a search in the catalogue: `&anio1=1400&anio2=1502`. With those two years, "Egipto" gave ten results on 25 December 2026, few enough to open them all. The address that opens one record, with its images, is `https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/` and the number of the record.

## The handwriting search of PARES

What earlier readers learned by using it:

- Its index is written in **modern spelling**: `vecinos` works where `vezinos` gives nothing. For odd words try the old spelling as well.
- It breaks words: "agotes" was indexed as "a gotes", and `gotes` found it.
- `~` searches nearby spellings (`exipcianos~2`), `*` completes a word (`vaquero*`), `&&` asks for two words on one page (`vaquero* && asturias`).
- The threshold is how sure the engine must be. Lower it (10, 5, 1) for rare words and look at the cuttings: most will be other words.
- Results come 25 at a time. "25 results" may be a ceiling and not a total.
- In a search over a whole series, an empty page may be a failure. Search again inside one book, where it says "0 páginas" when there is nothing.
- The number of the viewer, the shelfmark and the pencilled folio may disagree. Write all three.
- It misses words that are plainly there. A zero never proves absence.

## Describe what you found

For each document: archive and complete shelfmark · link and identifier of the record · date · title as catalogued · what kind of document · images · who appears · which group, and in which words · whether you saw the image, a transcription or only the entry · who has published it · what to read first and why. Then go on with [read-a-document.md](read-a-document.md).

What you only saw in the results page of an engine is a lead (`leads`). It is not data.
