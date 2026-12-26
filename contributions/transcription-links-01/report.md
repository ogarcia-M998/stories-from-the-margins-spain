# Claims joined to words that were already copied

26 December 2026. Made by Claude (claude-opus-5-6) under the direction of Óscar. **No document was opened and no image was read.** This batch adds no person, event or claim, and changes none. It joins claims of release 6.0.43 to the words that carry them.

## The gap, measured in release 6.0.43

Claims that stand and that a reader entered, without those that we deduce. Trial: a full build of 6.0.43 with this batch and with the change to `support.py` described below.

| Kind of claim | Claims | Show their words, 6.0.43 | Trial | No words at all, 6.0.43 | Trial |
|---|---|---|---|---|---|
| Names of groups | 11,615 | 2,549 (22%) | 3,248 (28%) | 8,189 | 7,373 |
| Kinship | 5,360 | 600 (11%) | 932 (17%) | 3,783 | 3,705 |
| Prosecution and punishment | 7,690 | 507 (7%) | 548 (7%) | 4,195 | 4,194 |
| Property | 1,629 | 474 (29%) | 474 (29%) | 801 | 801 |
| Places | 9,676 | 861 (9%) | 1,129 (12%) | 7,231 | 6,920 |
| Everything else | 33,576 | 3,363 (10%) | 4,440 (13%) | 24,882 | 23,648 |
| **All** | **69,546** | **8,354 (12%)** | **10,771 (15%)** | **49,081** | **46,641** |

"Show their words" is `evidence` = `transcribed` or `described`. The claims in neither column have a passage beside them that nobody has judged, or a quotation still to confirm. The figure of 5,141 in the README was typed by hand in release 6.0.32 and was out of date.

## How the links were made

2819 links: 2116 claims have words that support them, and 359 more have a passage beside them that a reader must still judge. 179 passages are new: their words were in our reports, between quotation marks, and in no passage.

A program looked for the full name of the person (two words or more, in any spelling recorded) in the passages of the same source and, where both give one, of the same page. A name that two people of that source share was left out. Then:

- `supports`: the word of the claim (name of a group, trade, place, relative, age, marital state) stands close to the name. For names of groups, trades and places, no word such as "son of", "wife of" or "widow" may stand between. A word inside the name itself never counts: Diego Canario is not from the Canaries because of his name.
- `supports`, for lists: the heading or the closing words of a list in register 3684 of the Aragonese chancery carry the word applied ("fuerunt reconciliati sequentes"), and the name stands in that list in our report. The heading supports the claim. The line with the name is joined as `not_judged`.
- `not_judged`: the passage names the person, and it is not certain that it carries the claim.

**What was checked.** The model read the words around the name for most of the 750 or so direct links about groups, kinship and places. For the 344 links to a list it read the headings and a sample of the names. For trades, ages and marital state it read samples of 45 to 60. It took out two claims about the wife of Domingo Machado, whose name differs, and tightened the rule after finding a wife's trade given to the husband. Nobody has read every link. No link was compared with the image.

**Left out.** Five passages that held notes or words of ours, and four that had been withdrawn before for the same reason. Where our report took the words from the catalogue of the archive, the passage says so (`archive_staff`).

**Added after release 6.0.44.** Two quotations of casas-correccion-26 did not match their own report letter by letter (one said "dela caridad" and the report "de la caridad"; the other "en numero" and the report "en número"). The two claims are joined here to the words as the report has them. They are not in the table above.

## What is left

The gap cannot be closed from what is already copied. About 46,600 claims in 3,441 sources need the document read again, or their report searched by a reader. Most claims about groups, kinship, justice, property and places without words: ACA, Cancillería, reg. 3684 (2,171); the published list of the xuetes of Palma in 1795 (950); the list of Gitanos of Puerto Real, 1783 (286); AGS, CCA, CED, 260 (222); ARCHV, Registro de Ejecutorias, caja 3371,35 (214). Prosecution and punishment gained least.

## The passages

### p1. ACA, Cancillería, reg. 3521

págs. 168-169. First written down in `corona-aragon-mudejares-06/report.md`.

«Don ferrando etc. Als noble magnifichs e amats consellers nostres lo portant veus de nostre general governador en lo principat Cathalunya veguer batle sotsveguer sotsbatle procuradors receptor e collidor dela leuda en la nostra Ciutat de Tortosa [...] Salut e dileccio En aquests proppassats dies fem arrendament al feel verguer de nostra audiencia Miquel delos arcos dela casa e forn de nostra moreria dela Ciutat de Tortosa per temps de x anys e per preu cascun any de doscents quaranta sols barchinonesos pagadors cascun any al receptor dela dita leuda [...] En virtut del qual arrendament lo dit Miquel delos arcos fonch posat en possessio pacifica del dit forn [...] Apres empero segons som Informats a Instancia e supplicacio del monestir e convent de sant geronim qui son creedors e reeben certes pensions de censals sobre la leuda dela dita Ciutat pretenent segons se afferma lo dit arrendament esser preiudicial ala dita leuda E per consequent ells obtengueren de nostra Magestat una provisio ab la qual sens coneguda de dret fon manat levar la possessio del dit forn al dit Miquel delos arcos en virtut dela qual Lo dit miquel es stat privat e spollat dela dita possessio en gran dan e preiuhi de aquell Lo qual ha recorregut a nostra Magestat significant nos lo dit arrendament no esser preiudicial ala dita leuda com ell sia prest e aparellat cascun any pagar a aquella les dites dotze lliures segons que en temps passat ha acostumat reebre del dit forn [...] E nos la dita supplicacio axi com a iusta e a raho consonant benignament admesa vos dehim e manam [...] que puix Lo dit Miquel delos arcos pague cascun any les dites dotze lliures durant lo temps del dit son arrendament ala dita leuda [...] restituiau e torneu restituir e tornar facau al dit Miquel delos arcos o a son procurador en possessio del dit forn e aquell li dexeu tenir regir e possehir pacificament [...] Dada en la Ciutat de Toledo a xii dies del mes de deembre del any dela nativitat de nostre senyor Mil CCCC Lxxviiii yo el Rey»

### p2. ACA, Cancillería, reg. 3522

pág. 316. First written down in `corona-aragon-mudejares-05/report.md`.

«Ferdinandus etc. Magnifico et dilecto consiliario nostro ludovico de cabanyelles gerentivices nostri generalis gubernatoris In Regno valencie Salutem et dilectionem Causam appellacionis ad nos emisse pro parte dilecti nostri Ioannis puig militis baiuli Civitatis xative a Sentencia per dilectum consiliarium et baiulum generalem nostrum dicti valencie Regni de consilio dilecti nostri Gondissalvi roiz legum doctoris prefate Civitatis valencie lata In causa seu questione que coram eo vertebatur Inter dictum Ioannem puig appellantem ex una et dilectum nostrum bernardum catala Civem dicte Civitatis appellatum partibus ab altera pretextu cuiusdam captive appellate margarita»

### p3. ACA, Cancillería, reg. 3522

págs. 315-316. First written down in `corona-aragon-mudejares-05/report.md`.

«Ferdinandus etc. dilecto nostro Michaeli diermendariz Militi Salutem et dilectionem Expositum extitit coram nobis quod in diebus Iamdiu preteritis per andream castello tunc procuratorem ut asseritur vestrum fuit venditus quidam servus nacione sarracenorum francisco valls cirurgico ville de Ciutedella Insule Minoricarum precio Sexaginta librarum monete dicte Insule cum eviccione In omni casu vestrorum bonorum Et ex Inde dictus servus fuit prout asseritur evictus per suum verum dominum In maximum dampnum et preiudicium predicti francisci valls exponentis [...] vos citamus vobisque dicimus et mandamus de certa sciencia et expresse quod Infra viginti sex dies post harum presentacionem vobis faciendam Inmediate sequentes compareatis per vos seu vestrum legittimum procuratorem [...] coram dilecto nostro Iohanne benedicto de colle legum doctore [...] Datum Barchinone vicesimo tercio decembris Anno a nativitate domini Millesimo CCCC Lxxx»

### p4. ACA, Cancillería, reg. 3537

págs. 196-197. First written down in `corona-aragon-mudejares-06/report.md`.

«Don ferrando etc. Al magnifich e amat conseller nostre mossen Guillem martorell conregent en lo offici de batle general nostre en lo regne de Valencia della de xucar Salut e dileccio Segons havem entes en pere caldes lo qual com saben solia regir e exercir offici de batle en la villa de Castello de xativa ab Trecents sous de salari ordinari cascun any lo qual offici de batle en lo temps que celebram les corts en la Ciutat de oriola fou revocat e abolit e proveyt que de alli avant lo dit pere caldes regis en la dita vila com a lochtinent vostre e no en son propi nom E Iatsia no li fon asignat salari algu aquell empero segons havem entes ha regit continuament la dita batlia com a lochtinent vostre ab molta diligencia e ab sa Industria ha augmentada e redreçada la moreria dela dita vila de Castello e fetes e procurades diverses utilitats ala dita Batlia sens que Iames en tot aquest temps que es passat deles Corts de oriola fins aci segons diu no ha reebut salari algu salvo discents sous per dos anyades que vos li haveu pagat per sos treballs [...] E considerada la relacio que tenim dela suficiencia e abilitat del dit pere caldes en regir lo dit offici e les utilitats que ab sa Industria ha procurades e pora procurar per avant a aquexa batlia e no seria deguda cosa que aquel a ses propies despeses fervis la dita batlia [...] dien cometem e manam a don Diego de torres nostre batle general en aqueix regne que tache al dit pere caldes per sos treballs [...] aquell salari que Iustament conexera deurli ser asignat [...] Datis en la Ciutat de Burgos a xxiii dies del mes de Iaver Any Mil quatrocents Noranta Set yo el rey»

### p5. ACA, Cancillería, reg. 3568

pág. 91. First written down in `corona-aragon-mudejares-01/report.md`.

«Cum superioribus annis obitu Abdorazme(n) mascor Sarraceni vacasset officium Alfaquini sarracenor(um) morarie n(ost)re Ciuitatis Valencie et eo tunc In ip(s)a moraria nullus sarracen(us) ad dictu(m) officium exercendum abilis Inueniretur»

### p6. ACA, Cancillería, reg. 3570

f. 79v. First written down in `chuetas/cancilleria-conversos.md`.

«...por los sucessores de aquell fueron vendidos quinze libras y doze sueldos censales a Joan Vidal [...][?] mercader de la dicha ciudat [...] E como çagueramente por la condempnacion fecha del dicho Vidal por essa sancta Inquisicion los dichos quinze libras treze sueldos hayan seydo a nos confiscados»

### p7. ACA, Cancillería, reg. 3592

f. 88r. First written down in `corona-aragon-judios-01/report.md`.

«Don ferrando etc. Al spectable magnifich amat co(n)seller e loct(inent) general n(ost)re en lo dit regne de Sardenya micer Joa(n) dusay doctor en cascun dret Salut e dilectio segons p(er) humil exposicio p(er) part del feel n(ost)re en Guillem ferrer m(er)cader habitador d(e)la n(ost)ra ciutat de castell de caller a nos feta hauem entes p(er) star ell absent de aqui e trobar se en aq(ue)sta ciutat de Barch(ino)na com los Jueus p(er) lo n(ost)re edicte general son stats repellits E se(n) son anats d(e)la dita ciutat de castell de caller no ha pogut cobrar algunes q(ua)ntitats dels dits Jueus qui aq(ue)lles aferma lo dit ferrer exponent li deue(n) p(er) diu(er)ses causes [...] ab tenor dela present a vos diem encarrega(m) e manam expressament e de certa sci(enci)a sots Incorriment de n(ost)ra Ira e Indignatio e pena de mil florins d or [...] q(ue) totes e qualseuol quantitats queus co(n)stara legittimament p(er) qualseuol causes esser degudes al dit ferrer suplicant p(er) los dits Jueus de qualseuol bens e deutes q(ue) en lo dit regne e en qualseuol part de aquell se trobara(n) deguts a aq(ue)lls dits Jueus paguen e facau pagar entegrament»

### p8. ACA, Cancillería, reg. 3595

pág. 318. First written down in `corona-aragon-cautivos-02/report.md`.

«p(er) part de Jacobo danio mercader genoues hauem entes q(ue) tractant aquell circa hun any fa en la n(ost)ra Ciutat de caller certa questio contra thomaso dela costa genoues lo qual segons preten li es deutor en suma de Mil ducats [...] li feu emparar vers Joan brea mercader genoues habitant en caller los quals deue del dit Costa cent trenta quatre ducats d or [...] en aço lo dit Jacobo danio se parti de caller p(er) a barberya p(er) hauer de rescatar certs catius xp(ist)ians alli detenguts e fent lo dit viatge es stat pres ab lo galeo q(ue) anaue a barberya p(er) raho que portaue coses de contrabando p(er) les n(ost)res galeres reals q(ue) tenim»

### p9. ACA, Cancillería, reg. 3621

pág. 87. First written down in `corona-aragon-esclavos-01/report.md`.

«Segons haue(m) entes per virtut de priuilegi als habitants en dita ylla atorgat qualseuol p(er)sona d(e)la dita Illa qui comprara catiu moro e tendra aquell en dita Illa e sera request p(er) qualseuol p(er)sona d(e)la dita Illa q(ue) tingue pres algun parent en terra d(e) moros que li vena e dexe aquell loy hage a vendre e a dexar preu p(er) preu segons li haura costat e aço p(er) obs de restatar e poder rebre de terra d(e) moros lo tal parent xp(ist)ia q(ue) en aquella stara catiu . E com p(er) part d en Bernat nicolau habitant en aqueixa Vila nos sia stat exposat q(ue) cerca deu o dotze anys ha q(ue) ell hauia comprat hun catiu moro appellat cassi lo qual hage tengut en la dita Illa tot lo dit temps [...] per part del dit moro li sie stat mogut partit de restat lo qual ell hagues acceptat e p(er) donar en aquell conclusio hagues passat lo dit Catiu moro en Mallorques a ses despeses [...] li es stat emparat en la dita Ciutat d(e) Mallorca a Instancia d(e) moss(en) Anthoni vi[...] com a procurador d(e)la muller de Andreu vizcay habitant en la dita Illa lo qual de present sta pres en terra de moros»

### p10. ACA, Cancillería, reg. 3633

págs. 61-62. First written down in `corona-aragon-mudejares-07/report.md`.

«Ferdinandus etc. Magnifico et dilecto consiliario nostro Ludovico de cabanyelles militi Locumtenenti generalis gubernatoris in regno valencie seu eius surrogato Salutem et dileccionem Causam denunciacionis criminalis positam per procuratores fiscales et morey sarracenam loci de cotes qui dicitur esse vitalis castelladoriz olim de blanes domicelli contra Michaelem Ioannem de Cervato domicellum et alios causis et racionibus apud acta deductis In qua confectus fuit processus absencie usque ad sentenciam diffinitivam exclusive et ante illius publicacionem ipse Michael Ioannes de cervato ut asseritur comparuit quequidem causa terminari non potuit cessante regia audiencia que celebrabatur ab illustre infante Enrico Locumtenenti generali Serenissimi domini Regis patris et domini nostri celebris memorie in qua dicta causa actitabatur vobis de cuius fide sciencia et animi integritate ad plenum confidimus ipsis procuratoribus fiscalibus et dicta morey sarracena suplicantibus duximus comittendam prout comittimus per presentes Mandantes vobis pro prima et secunda iussionibus sub pena florenorum auri quingentorum nostris Inferendorum erarijs quod vocatis et auditis partibus predictis et alijs quos duxeritis vocandos et audiendos de et cum consilio Ioannis alegret legum doctoris Civitatis valencie qui ut dicitur fuit aprobatus In Iudicem per partes ipsas de causa ipsa cognoscatis Itaque si dicti delati eorum personas in vestro posse exposuerint per processum presencie secundum foros et privilegia regni eos detineatis in carceribus aut aliter procedatis prout qualitas criminum de quibus delati sunt exhigit proferendo sentenciam diffinitivam intra dies tres computandos a die quo processus fuerit in puncto acordij Et si dicti delati distulerint aut noluerint personas suas in posse vestro seu curie nostre ponere et Ius ac Iusticiam facere in dicto processu denunciacionis contra illos posite proferatis sentenciam intra alios tres dies contra eosdem delatos absentes dummodo processus contra eosdem in casu absencie foridice factus processerit Ubi vero dictus processus foridicus non processerit volumus et mandamus vobis eodem sub pena quod de novo fiat contra dictos absentes delatos processus secundum foros regni Inquo diffinitivam sentenciam proferatis Iuxta ipsorum delatorum demerita procedendo super eisdem breviter sumarie et de plano veritate facti solummodo attenta malicijs et diffugijs omnibus procul pulsis [...] Datum in nostra Civitate Trogilli die xviij mensis februarij anno a nativitate domini Millesimo CCCC Lxx Nono yo el Rey. Ludovicus gonçalez mandato Regio facto per vicecancellarium qui eam vidit»

### p11. ACA, Cancillería, reg. 3639

págs. 255-256. First written down in `corona-aragon-mudejares-04/report.md`.

«Ferdinandus etc. Magnifico et dilecto consiliario nostro honorato berengario mercader Bajulo generali Regni valencie salutem et dilectionem Sicut Intelleximus exposicione Maiestati nostre facta pro parte procuratorum Reverendissimi cardinalis Episcopi valencie et electi abbaciatus vallis digne cum comissionibus et provisionibus nostris per ipsos obtentis propter varias suspiciones quas habent adversus ordinarium assessorem et locumtenentem vestrum In causis recursuum vallis de alfandech et sarracenorum illius que est dicti abbaciatus remoto eodem assessore dedimus vobis In assessorem dilectum consiliarium et regentem cancellariam nostram Iacobum rossell legum doctorem et dictum locumtenentem vestrum amovimus ab omni cognicione dictorum recursuum [...] Acciditque superioribus diebus quod Iusticia dicte vallis comprehendit In eadem duos sarracenos homines vagos qui xative quoddam grande furtum comisserant et illud traxerant propter quod cum procederet contra illos ut eos debite puniret per procuratores fisci nostri fuit posita quedam scriptura recursus coram dicto locumtenente vestro qui statim providit Inhiberi dictum Iusticiam ne contra dictos sarracenos coram ipso Iusticia denunciatos procederet donec dictus recursus fuisset purgatus [...] Idem assessor dictum recursum purgavit remisitque causam dictorum delatorum dicto Iusticie Inhibicionem pretactam ei factam tollendo Iusticiaque ipse dicto recursu purgato et Inhibicione ipsa sublata ad execucionem dictorum latronum processit et eos convictos sicut erant ut fertur digni suspendio vitam finire cohegit [...] scribe ipsi recusarunt eam tradere asserentes habere preceptum In contrarium [...] Datum Cordube vj Aprilis Anno a nativitate domini Mº CCCC Lxxxij»

### p12. ACA, Cancillería, reg. 3644

pág. 172. First written down in `corona-aragon-mudejares-02/report.md`.

«ali de medina moro en nombre e assi como procur(ador) delos delantados e aliama delos moros dela dicha Ciudat»

### p13. ACA, Cancillería, reg. 3644

pág. 174. First written down in `corona-aragon-mudejares-02/report.md`.

«nos han supplicado humilmente yuce el pin(t) alfaquij y mahoma aguen moros dela dicha aliama assin en nombre suyo proprio como en nombre de officiales y procuradores dela dicha aliama»

### p14. ACA, Cancillería, reg. 3649

págs. 248-249. First written down in `corona-aragon-mudejares-04/report.md`.

«Ferdinandus etc. Magnifico dilectoque consiliario et camarlengo nostro Ludovico de cabanyelles militi gerentivices nostri generalis gubernatoris In regno valencie vel eius In officio locumtenenti salutem et dilectionem ut Intelleximus ad Instanciam regii fisci nostri In eodem regno valencie fit per vos processus contra non nullos creditores et seu emptores baronie de arenos site In dicto Regno et contra non nullos milites cives et habitatores et alios vicinos ipsius regni et eciam aliquorum locorum et villarum regni nostri Aragonum occasione cuiusdam Insultus et secute necis In personam francisci farçola quondam domicelli dicte valencie civitatis habitatoris et non nullorum christianorum et sarracenorum vicinorum et habitatorum ac vassallorum dicte baronie et loci de cortes quem tenet et possidet nobilis et dilecta nostra Margarita dixar uxor dicti quondam francisci farçola [...] sed eciam contra dictos vicinos habitatores et vassallos dictorum baronie et loci de cortes atque ita ut asseritur ad Instanciam dicte Margarite dixar uxoris dicti quondam francisci farçola fit processus contra dictos occisores dicti quondam viri sui complices consiliarios et coadiutores dictorum necem dicti viri sui perpetratorum [...] cum omni celeritate circa expedicionem dictarum causarum Iusticia mediante omnibus dilationibus superfluis repulsis Intendatis [...] Datum In villa sancte fidei die xvij mensis Marcii anno a nativitate domini Mº cccc lxxxxijº yo el Rey»

### p15. ACA, Cancillería, reg. 3654

págs. 199-200. First written down in `corona-aragon-mudejares-03/report.md`.

«vos eunde(m) petru(m) berastegui du(m) vita(m) duxerit(is) In humanis carcerariu(m) dicti carceris facimus»

### p16. ACA, Cancillería, reg. 3657

págs. 188-189. First written down in `corona-aragon-teruel-1504-01/report.md`.

«Millesimo quingentesimo Quarto dia lunes primero del mes de abril en la sala del consejo dela ciutat de Teruel del Regno de arago(n) aJustados y congregados el Senyor muy Reuerendo micer Joan de loaysa Inquisidor dela heretica y apostatica»

### p17. ACA, Cancillería, reg. 3667

págs. 148-149. First written down in `corona-aragon-mudejares-05/report.md`.

«Nos ferdinandus etc. Intenditis vos magnificus et dilectus coperius noster guillermus sanchiz Alcaydus et capitaneus arcis et ville nostre peniscole fabricare et armare quandam birremem contra sarracenos maria nostra et subditos nostros Infestare et damnificare venientes quod opus utile profecto et acceptum est nobis Sed cum Impensas multas Inducat fuit vestra parte magestati nostre humiliter supplicatum quo facilius eas portare valeatis dignaremur vobis facere graciam et donacionem de Iure quinti curie nostre pertinente de predictis sarracenis quos faciet dicta birremis vestra sive sola sive simul cum alijs navigijs hominum dicte ville peniscole [...] damus donamus et graciam facimus vobis dicto guillermo sanchiz de Iure quinti sarracenorum que amodo cum dicta birreme sola vel una cum alijs navigijs per homines dicte ville armatis capientur Iure belli Ita quod quintum predictum sarracenorum capiendorum ut predicitur nobis pertinentem retineatis penes vos et In utilitates vestras convertatis [...] Datum In nostris felicibus castris agri Civitatis Granate xº die mensis Novembris anno a nativitate domini Mº CCCC Lxxxxj yo el Rey»

### p18. ACA, Cancillería, reg. 3674

pág. 386. First written down in `corona-aragon-mudejares-06/report.md`.

«El Rey Bayle general porque los amados nuestros Rodrigo de salcedo bayle dela nuestra villa de Algezira y Ioan gonbao dela dicha villa nos han fecho relacion quel dicho Ioan gombao tiene en la moreria dela dicha villa un forno de cozer pan so directa senoria y censo del spital dela dicha villa y que algunos moros havrian Intentado de hazer otros fornos en la dicha moreria alo que si se diesse lugar seria en total perdicion del dicho forno y danno del dicho ospital que perderia el dicho censal porque los moros yrian antes al forno del moro que lo hiziesse que no al que oy es y nos han suplicado que porque la dicha moreria es aumentada y se spera aumentar en vezindat fuesse de nuestra merced no dar lugar a que forno alguno alli se faga sino solo uno el qual los dichos Rodrigo de salzedo y Iuan gombao querien hazer siendoles stablescido e nos havemos lo assi por bien por que vos mandamos y encargamos que deis licentia y establezcays a los dichos salzedo y gombao el dicho forno con la entrada y censo que a vos parescera como nos con la presente ge les stablesciemos [...] y es nuestra voluntad y vos mandamos que otro ningun forno no se ha fecho en la dicha moreria en perjuyzio del que ya es y del que nuevamente por los sobredichos se hara [...] Datis En la villa de monço A seys dias del mes de Iunio Anno mil D x yo el Rey. Torres Secretarius [...] al noble magnifico e amado consejero e bayle general nostre en el reyno de valencia don ferrando de tosses(?)»

### p19. ACA, Cancillería, reg. 3684

pág. 310. First written down in `inquisicion-barcelona-18/report.md`.

«Adveniente autem die Sexta predicti mensis madii et anno quo supra Comparuit dictus franciscus Vilella procurator dicte angeline ree et obtulit quandam cedulam cuius tenor talis est»

### p20. ACA, Cancillería, reg. 3684

págs. 315-316. First written down in `inquisicion-barcelona-18/report.md`.

«Quibusquidem peractis predicta Angelina Vilella humiliter per R. P. suas suplicavit se a carceribus sancte Inquisicionis liberari et alia fieri que fuerint Juris et racionis»

### p21. ACA, Cancillería, reg. 3684

págs. 314-315. First written down in `inquisicion-barcelona-18/report.md`.

«Subsequenter vero die quinta mensis Junii et anno quo supra XCo Septimo coram prefatis Reverendis dominis Petro pariente Inquisitore et Petro buada decretorum doctore Canonico et vicario generali Rmi domini Episcopi Barchinonensis In palacio regio Judicium tenentibus et pro tribunali sedentibus comparuit dictus venerabilis Martinus ximenez promotor fiscalis sancte Inquisicionis Qui Instanter peciit et requisivit dictam angelinam vilella remediis quibus decet compelli ad abjurandum omnem hereticam pravitatem et signanter speciem heresis de qua fuit Inculpata et alias provideri super premissis ut Juris fuerit et racionis»

### p22. ACA, Cancillería, reg. 3690

pág. 240. First written down in `corona-aragon-mudejares-02/report.md`.

«certa bandositat sia stada (e) fos entre homar de exea (e) faraig de exea (e) lo dit eça (e) sos fills moros d(e)la dita aliama de vna part (e) los gacenis»

### p23. ACA, Cancillería, reg. 3698

pág. 133. First written down in `corona-aragon-mudejares-03/report.md`.

«Inter fomat vineyma serracenu(m) d(i)c(t)e Ciuitat(is) paupere(m) et mis(er)abile(m) p(er)sona(m)»

### p24. ACA, Cancillería, reg. 3800

f. 108v. First written down in `cataluna-registros-enrique-02/report.md`.

«Infant etc. Als alcadi Jurats e Aliama dels moros dela ciutat de leyda la gracia del S. R. Ab gran clamor es stat exposat dauant la alteza n(ost)ra per part de ali fogaça moro dela dita Aliama e loctinent de Alcadi general dient que jatsia Mahoma de belluis alcadi general en los Regnes darago valencia e principat de Cathalunya lo agues creat loctinent de Alcadi seu en la dita Ciutat de Leyda Empero apres lo dit offici de loctinent de Alcadi li fonch confirmat e de nou atorgat a vida sua per la Immortal memoria del Sere(nissi)mo S. R. don Joan ab son opportu priuilegi dat en barcelona a xx dies del mes de Setembre en lany dela nat(iuitat) de n(ost)re senyor mil CCCC Lxxvii del qual nos es stada feta fe e per lo qual les dites coses e altres largament se demostren e que no obstant les dites confirmacio e noua concessio lo dit Alcayt general Mahoma de belluis a Induccio e prechs de algunes persones mogudes per mic(er) ramon florença de aqueixa dita Ciutat hauria creat procurador seu lo dit mic(er) Ramon florença conferint e donant li ple e bastant poder de reuocar ell dit alifogaça del dit offici de Loctinent de Alcayt e crear ne altre en loch seu e axi lo dit mic(er) Ramon florença en virtut del dit poder ha reuocat al dit Alifogaça del dit offici e Intimat e manat a vosaltres que de aquella ora auant nol tingau per loct(inent) de Alcayt sino per persona priuada e manat axi mateix al dit Alifogaça no vse pus del dit offici ne sen trameta de aquell Intimant e requirint a vosaltres o la maior part de aqueixa Aliama nomenassen e eligissen algun altre moro per loct(inent) de Alcayt que ell hi prestaria sa auctoritat e decret com a procurador del dit alcayt general segons que per los actes de aço fets dels q(ua)ls ensemps ab la copia del dit priuilegi del dit Alcayt general nos es stada feta fe de dites coses largament se demostre Suplicant nos humilment que puix ell es confermat e creat Loctinent de Alcayt per la prefata Inmortal memoria del dit S(eny)or Rey don Joan e de justicia sens demerits seus precedents vist que la concessio del dit offici es confirmada e atorgada per lo dit S. R. no pot ni deu esser reuocat ne priuat»

### p25. ACA, Cancillería, reg. 3800

f. 122v. First written down in `cataluna-registros-enrique-02/report.md`.

«Nos Infans Enricus etc. exposit(um) fuit humil(ite)r coram nob(is) per te abram coffen Judeum Ciuitat(is) Gerunde q(uod) ysach mercadell q(uondam) Judeus eiusde(m) Ciuitat(is) veniens ad morte(m) eius vltimum condidit Testamentum Inquo Inter cetera tutores et suo tempore curatores eius filiis elegit Cresques bellsom et te dictum abram exponentem Dictusq(ue) Cresques vite concessit [for vita excessit] sicq(ue) tu solus tutor et curator dictor(um) pupillor(um) relictus es et non vales bona dictor(um) pupillor(um) procurare ex quo dictus contutor tuus superstes non est: humil(ite)r igitur nob(is) suplicasti vt loco dicti»

### p26. ACA, Cancillería, reg. 3801

img 114. First written down in `cataluna-registros-enrique-01/report.md`.

«Infant etc. Als Adelantats consellers e altres officials d(e)la Aljama de Juheus dela Ciutat de Tortosa aquis pertanga eles presents seran presentades la gra(cia) del S. R. sua [struck: e nostra]. bonjua jona yantho de palencia benuenist cohen Mosse aroni Mosse leui Iento toledano Juceff cap, e en Salom albar Juheus dela dita Aljama ab gran clamor nos han exposat dient que axi com ells contribuexen en tots los carrechs e mals dela dita Aljama es de raho e iusticia se allegren dels officis e benefficis de aq(ue)lla segons que los altres Juheus dela d(i)ta Aljama e deles altres Juheries axi del Regne de Arago com del p(re)sent principat de Cathalunya fan(t) empero que vosaltres per v(ost)res p(ro)pries [115] passions int(er)essos sens causa ne raho alguna los expellin e foragitau de tots los officis dela dita Aljama en gran dan e p(re)iuhi de aquells lo que no podeu ni deueu fer Supplicantsnos per co humilment sobre les dites coses los deguessem prouehir de opportu e condecent remey de iusticia E nos vista lur supplicacio esser iusta e a raho e iusticia conforme vist que com dit es puix contribuexen en tots los carrechs e mals dela dita Aljama es deguda cosa e molt pertinent se alegren e vsen p(er) lo semblant d(e)ls officis e benefficis de aquella / Per tant ab tenor deles p(re)sents e de n(ost)ra certa sci(enci)a vos dehim e mana(m) sots Incorriment dela Ira e Indignacio del dit S. R. e n(ost)ra e pena de mil florins dels bens dels contrafaents hauedors e als coffrens reyals aplicadors q(ue) no obstant qualseuol prouisio lo contrari disponent admetau en qualseuol eleccions p(er) vosaltres dacivant fahedores als officis de aqueixa dita Aljama los sobredits bonjuha yona yantho de palencia benuenist cohen Mosse aroni Mosse leui Iento toledano Juceff cap e en Salom albar Juxta serie e tenor de hun priuilegi p(er) lo dit S. R. ala dita Aljama atorgat en la Ciutat de Leyda exceptat emp(er)o que per bons respectes no volem q(ue) los dits bonjua yona e yanto de placencia [sic] sien admesos en offici de clauari E guardau vos en alguna man(er)a de fer lo contrari si la gracia del dit senyor Rey e n(ost)ra vos es cara e la sobredita pena desijau euitar Dat(a) en barch(in)o(n)a a xxxj d agost en lany d(e)la nat(iuitat) de n(ost)re Senyor Mil CCCC Lxxxiiij El Infante»

### p27. ACA, Cancillería, reg. 3824

págs. 230-231. First written down in `corona-aragon-letras-11/report.md`.

«Jacobus de luna etc. Dilecto dicti domini Regis Anthonio arnaldo pla canonico sedis barchinone salutem et dilectionem. Accepimus litteras vestras que date fuerunt barchinone die vicesima secunda mensis et anni presentis et subscriptis In et cum quibus asseritis vos esse Judicem delegatum a Reverendissimis Joanne anthonio cardinali alexandrino apostolice sedis legato ac In spiritualibus et temporalibus vicario generali super divortio ac separatione tori mutue habitationis per magdalenam moges petito contra bartholomeum gaya eius virum nobisque humiliter supplicatis ut attenta litis pendentia que coram vobis super predictis esse asseritis ipsam magdalenam una cum bonis suis vobis restituere ac remittere dignaremur ut hec et alia In In dictis vestris litteris ad quas nos refferimus latius enarrantur. De quibusquidem litteris non parum admiratur fisci procurator cum Ita notarie(?) sub exquisito colore Regiam Jurisdictionem occupare ac perturbare temptetis atque nemini(?). Nam dicta Magdalena moges Impetita diu est et de presenti accusata de adulterio ad Instantiam eius mariti In Regiis carceribus capta detinetur cuius adulterii cognitio et punitio ad dominum Regem seu ad nos ut eius locumtenentem generalem pertinet et spectat nec predicta litis pendentia per vos asserta dicte accusationi criminali super dicto pretenso adulterio obstat. Eapropter supplicante nobis humiliter dicto bartholomeo gaya ac fisci Regii procuratore pro manutenentia regie Jurisdictionis harum serie vos requirimus et monemus ut a predicta repetitione tam Illicite et Impertinenter facta desistatis et amplius super hiis Regiam curiam non perturbetis nec Regiam Jurisdictionem occupare temptetis sed dictas litteras et omnia et singula per vos super his facta et enantata revocetis anulletis et cancelletis aut si rationes aliquas habebitis cur ad hec minime teneamini eas sexta die non feriata post presentium presentationem veniatis allegaturus coram nobis In Regia audiencia et Regium bancum Informaturus. Alioquin procedemus contra vos et bona vestra per opportuna remedia In similibus observata prout Invenerimus de Jure et consuetudine fieri debere. Datis barchinone die vicesimo sexto Maii anno Millesimo Quingentesimo octavo. franch Regens. Petrus belloch ex provisione facta per Regentem cancellariam visa per Orrit vice advocatum.»

### p28. ACA, Cancillería, reg. 3827

pág. 144. First written down in `corona-aragon-cautivos-02/report.md`.

«anar e tornar e fer los fets en les dites parts de bogia e alger e altres segons eren abans dela emanacio de les dites l(et)res closes [...] haue(m) deliberat remetre les a vos que vehent les dites coses e hoint les dites parts fareu prouehir en aq(ue)lles degudame(n)t e a benefici del dit pere Jou dels mercaders e parts querelants [...] encara dels Juheus e bens de aq(ue)lls detenguts [...] per man(er)a que a les dites coses sia degudame(n)t e Justa prouehit e no se haie a fer Justa querela sobre les dites coses e sobre lo deliurame(n)t del dit pere Jou tendreu tota pratica e diligencia a vos possible [...] Dat(um) barchin(on)e a xxvi del mes de Setembre en lany dela nat(iuitat) de n(ost)re Senyor Mil CCCC Lxxxij pages vic(ecance)ll(er)»

### p29. ACA, Cancillería, reg. 3858

f. 27v. First written down in `cataluna-registros-enrique-02/report.md`.

«Infant do(n) Enrich etc. Als noble magnifichs e amats nostres los portantveus de general gou(er)nador en lo principat de Cathalunya alguatzirs veguers sotsueguers batles sotsbatles porters verguers e altres officials axi reyals com altres aqui p(er)tanga e request sera salut e dilectio: La Magestat del dit S(eny)or R(ey) en virtud del poder a sa ex(cellenci)a atorgat per la Cort general del p(ri)ncipat de Cathalunya ab sa reyal sentencia ha pronunciat que totes terres proprietats e heretats les quals durants les dites turbacio(n)s passades son stades preses e occupades sien de continent restituhides e tornades als primers senyors e possehidors de aq(ue)lles o a lurs hereus o hauent causa dells en la forma e manera q(ue) aq(ue)lls tenie(n) e possehie(n) abans deles dites turbacio(n)s: la qual sentencia te força de acte de Cort e se(n)se excepcio alguna deu esser p(er) vosaltres complida e exequtada Juxta serie e tenor de aq(ue)lla: E com abans deles dites turbacio(n)s Salamo cofen Jueu possehia e tenia hun ort en la vila p(re)sent de agramunt situat dauant la torre cantonera del portal de sio dela dita vila: del qual es stat despullat durant les dites turbacio(n)s: ha p(er) ço a nos suplicat sia merce n(ost)ra manar lo restituhir en la possessio del dit ort segons lo tenia e possehia abans deles dites turbacions: E nos la dita supplicacio benignament admesa p(er) obs(er)uanca dela dita sentencia Reyal a vosaltres e a quiscu de vos dihem e mana(m) expressament e de certa sc(ienci)a sots obteniment de n(ost)ra gracia e amor e pena de Mil florins d or als cofrens del dit Senyor Rey aplicadors que en nom e per part del dit Senyor Rey e n(ost)ra aprengau lo dit ort e v(ost)res mans e doneu e lliureu ab tot effecte la possessio de aq(ue)ll al dit Salamo cofen o a son procurador en la forma e manera quel tenia e possehia abans deles dites turbacions la forma dela dita Real sentencia ala vngla obs(er)uant: Car nos a major cautela vos cometem e acomanam n(ost)res veus e bastant poder ab la p(rese)nt Dada en la vila de agramunt e xiiii de Setembre [struck] en l any dela natiuitat de n(ost)re senyor Mil CCCC Lxxxii falco R(egens)»

### p30. ACA, Cancillería, reg. 3859

img 257. First written down in `cataluna-registros-enrique-01/report.md`.

«Infans Enricus etc. Dilecto n(ost)ro Baiulo Judeor(um) Ciuitatis Gerunde salutem et dilectionem: Quoniam videre volum(us) et In regio Consilio recognosci facere Inquisicionem p(er) vos receptam aduersus et contra abram vinas[?] del portal Judeum dicte Ciuitatis Gerunde delatum q(uod) in domo sua cudit et seu fabricauit aut cudi et fabricari fecit et p(er)misit falsam monetam et alios delatos de fabricac(i)one dicte false monete: Eapropter fisci procuratore Curie Regie nobis humil(ite)r supplicante vobis dicim(us) et districte precipiendo mandamus sub pena florenorum auri quingentor(um) q(uod) presentib(us) acceptis dictam Inquisicionem si perfecta no(n) fuerit sin aute(m) cum summa cura diligencia eam p(er)ficiatis qua p(er)fecta eam vel illius copiam fidem ferente(m) clausam et sigillatam nobis seu regiam thesaurariam regenti p(er) fidum latore(m) mittere curetis vt ea visa et in regio Consilio recognita sup(er) p(re)dictis debite prouidere valeam(us) Interim vero de p(er)sonis eorum quos p(er) merita processus culpabiles reperietis vos assecurabitis nec ad componendum absoluendum condemnandum remittendum vel modo aliquo relexandum dictos delatos aut aliquem ex eis vllaten(us) procedatis: [...] Dat(um) in villa de figueriis die octauo Marcii anno a nat(iuitate) domini Millesimo Quadringentesimo nonagesimo primo boteller R(egens)»

### p31. ACA, Cancillería, reg. 3862

pág. 44. First written down in `corona-aragon-cautivos-03/report.md`.

«En dies passats com fos stat trobat vn sclau negre de nacio de alarbs appellat Joan de edat de trenta anys o poch mes qui fogia en les parts o muntanyes de Cerdanya fon portat al magnifich e amat co(n)seller n(ost)re micer francesch franch loctin(en)t de portantveus de general gouernador enlos comdats de Rossello e Cerdanya qui rebe aq(ue)ll e com celas son senyor trames en diu(er)ses parts per saber de qui era e restituyr loy cobrant les despeses e feta aquesta diligencia p(er) molts dies com no trobas senyor com a bens vacants es stat fet n(ost)re y axi aq(ue)ll p(er) n(ost)re manament ha liurat al amat n(ost)re en berthomeu ferrer qui ha tengut carrech de fabricar n(ost)res galees lo qual p(er) n(ost)re manament lo ha liurat al noble e amat cavalleriç maior n(ost)re don Jaume de cardona capita de n(ost)res galees hon sta al rem E com lo dit micer franc haia fet moltes despeses axi ales guardes qui l trobaren com en vestir lo com stigues despullat e fahent lo curar com se hagues trencat lo bras com en cobrar lo del Regne de Valencia hon era fugit sens hauer fruit algu de ell les quals despeses es cert a nos munten a mes de dehuyt ducats [...] a raho de vint quatre sol(id)os barch(inone)n(se)s [...] Gerona a viij dies del mes de octubre [...] Mil Cinchcents e tres»

### p32. ACA, Cancillería, reg. 3862

f. 5v. First written down in `corona-aragon-burdeles-01/report.md`.

«Nos fdon ferrando etc. p(er) q(ue) som Informats que moltes dones publiques y algunes altres q(ue) viuen desonestament del guany e quest publich stan e habiten en les cases hon se acostuma tenir lo studi dela p(rese)nt vila e hon los studians solien tenir sa habitacio e en altres parts e lochs Incomodos entre dones honestes e casades e aço en gran dany y total destrucio del dit studi e desohonor dels habitants en dita vila. Car p(er) la continua conuersacio de dites dones de cascun Jorn se segueixen scandols e molts Inconuenients en dita vila cosa certament de mal exemple e que redunda en deseruey de n(ost)re senyor en ofense e dany e v(er)gonya d(e)la cosa publica de dita vila e habitants en aquella: E com a nos com a Rey y Senyor y cap d(e)la cosa publica de dita vila se p(er)tanga e se sguarde prouehir e remediar semblants abusos danys e Inconuenients e que dites dones publiques e auemorades rameres e altres desonestes stiguen Juntament en loch apertat e totalment separades d(e)la conuersacio e comunicacio deles altres dones honestes e casades p(er)q(ue) p(er) llur conuersacio e vicinitat no puguen rebre algun dany e mal costum e trobant nos present en dita vila haiam fet cercar algun loch hon les dites dones hajen a star e nos trobe altre mes ydoneo e competent q(ue) es hun pati situat detras lo bordell hon vuy les altres dones publiques stan lo qual es den franci maler notari e(n) dita vila e affronta ab hun hostal del dit bordell que es del dit maler e ab altres cases del dit bordell q(ue) son dels hereus den ceruoso e ab hun ort qui es dels hereters de moss(en) Joan maura: Per tant ab tenor dela present de n(ost)ra certa sciencia expressament e deliberada prouehim statuhim e ordenam q(ue) en lo dit pati dessus confrontat sien fetes cases ahon les dites dones publiques rameres e auemorades e altres q(ue) viuran desonestament de guany e quest publich qui vuy son en dita vila y p(er) auant hi arribaran sien tengudes star e habitar e no en altra part ni loch algu d(e)la dita vila sots pena de Cent asots p(er) la vila e que dites cases sien fetes e obrades p(er) lo dit franci maler p(er) esser seu lo dit pati totes encerrades ab vna porta o dues principals E en cas q(ue) lo dit franci maler ho recusas o no volgues fer q(ue) llauors stimar lo dit pati p(er) dues persones vna p(er) sa part y altra p(er) part dels Consols dela present vila y pagada la vera stimacio de aquell al dit franci maler q(ue) los dits Consols puguen fer en lo dit pati les dites coses E puguen vendre e arrendar o tributar aquell ala persona o persones q(ue) be vist los sera p(er) q(ue) facen en aquell les dites cases p(er)a la habitacio deles dites dones e no p(er) a altre vs ni exercici algu E p(er) q(ue) poria esser q(ue) per temor q(ue) la present p(ro)uisio p(er) nos o per n(ost)res successors no fos en algun temps reuocada o mudada se posaria alguna dificultat o dubte en obrar les dites coses en lo dit pati p(er) les moltes despeses q(ue) p(er) ala fabricatio de aquelles se offreixen p(er) no restar»

### p33. ACA, Cancillería, reg. 3900 bis

pág. 420. First written down in `corona-aragon-moriscos-01/report.md`.

«el gouernador don Jer(onim)o de Cabanillas»

### p34. ACA, Cancillería, reg. 3918

págs. 283-284. First written down in `corona-aragon-cautivos-10/report.md`.

«cum thomas de provincia calabrie contra sarracenos fidei nostre Inimicos debellando in Insula gerbarum In servicio catholici regis ferdinandi patris et avi nostri eterni nominis gentes pagana nares et manum sinistram absciserunt et etiam manum aliam obtruncarunt ac In Capite et corpore suis viginti quinque Ictus dederunt taliter quod tunc non solum pro semimortuo verum etiam In captivitate remaneret per tempus circiter annorum xij et exinde ab eisdem sarracenis fuit liberatus solutis prius ducatis auri septuaginta Et quia ipse thomas non potest Illos solvere Infra spacium Inter eos conventum ad quod fidejussores sui obligati remanent [...] per annos quinque»

### p35. ACA, Cancillería, reg. 3924

págs. 451-452. First written down in `corona-aragon-cautivos-03/report.md`.

«por parte de pau serra con su muger e hijos y vn hermano y dos hermanas, monferrat gomilla, Miguel gomilla pau pons y otros hombres mugeres y niños q(ue) fueron tomados por Catiuos en la villa de maho y lleuados ala ciudad de Alger al t(iem)po q(ue) los Turcos entraron en la dicha villa [...] se hallan sin dineros por hauerles sydo saqueados todos sus bienes muebles [...] q(ue) es venido con rehenes a supplicarnos»

### p36. ACA, Cancillería, reg. 3950

pág. 45. First written down in `corona-aragon-moriscos-01/report.md`.

«En los dias passados con n(uest)ra patente prouision de n(uest)ra mano firmada por las causas en ella contenidas ala qual nos referimos como vereys fezimos gracia y merced a n(uest)ro secretario Gaspar sanchez de orihuela enlos bienes de Joan lopez morisco de la n(uest)ra Ciudad de teruel a n(uest)ra Camara y fisco Regio por el officio dela sancta Inquisicion confiscados fasta en quantia de dozientos ducados de oro E porq(ue) se duda quel receptor a quien la dicha prouision va dirigida ponga alguna dilacion y difficultad en la paga [...] n(uest)ra voluntad es q(ue) aquella sea effectuada»

### p37. ACA, Cancillería, reg. 3957

pág. 347. First written down in `corona-aragon-cautivos-03/report.md`.

«por parte de doña Joana de castriota nos ha sido fecha relacio(n) q(ue) los años passados embio a bernaldino morello su criado ala velona por rescatar catiuos de poder de turcos y q(ue) assi fue con seguredad de tregua fecha entre la prouincia de tierra de otra(n)to y la velona por medio del conde de muro gouernador entonces dela dicha prouincia / con el sanjac dela dicha velona [...] rescato veynte y seys xp(ist)ianos con todas las cautelas necessarias y acostu(m)bradas [...] pidio licencia al vaynode que quedaua alla en lugar del dicho sanjac [...] sin causa ni razo(n) alguna despues de hauer pagado todo lo q(ue) deuia pagar tomaro(n) preso al dicho bernaldino con todos los catiuos q(ue) hauia rescatado y los ataro(n) con hierros a los pies y a las manos y a la cabeça y assi los tuuiero(n) por muchos dias quasi sin comer ni beuer de manera q(ue) quedaua en malos terminos y por miedo de muerte q(ue) cada dia les amenazaua(n) q(ue) los matarian [...] les fue forçado fazer taglia / y la dicha doña Juana por rescatar el dicho bernaldino y los otros catiuos y rescatados huuo de embiar setecie(n)tos ducados p(ar)a cumplir el dicho segu(n)do rescate y los Interesses [...] q(ue) se proceda contra los dela dicha velona ala execucio(n) real y p(er)sonal rigurosame(n)te por todas»

### p38. ACA, Cancillería, reg. 3972

pág. 139. First written down in `corona-aragon-cautivos-04/report.md`.

«Capitanei Dionisij ferrer»

### p39. ACA, Cancillería, reg. 3974

pág. 150. First written down in `corona-aragon-cautivos-09/report.md`.

«Informatione perhumili per quasdam literas a locumtenente gerentisvices generalis gubernatoris regni valentie Ultra Saxonam emanatas et nobis et In Sacro regio Consilio In publica forma exhibitas per dilectum nostrum Joannem barro fratrem ordinis Sancti francisci Intelleximus quod diebus longe deCursis quedam eius soror nomine catherina barrona fuit per sarracenos christiane fidei Inimicos capta et In miseram servitutem redacta que postmodum non nullis pijs Elemosinis et aliquarum personarum Subsidijs fuit a Captivitate ipsa Redempta et In propriam libertatem posita et quod pro redemptione eius facta solvi debent octuaginta et quatuor auri Uncie cuidam mercatori nomine petro narbaez Civitatis Cartaginensis et Cum ipsi sint pauperes nullaque bona habeant quibus dictum precium solvere possint [...] has autem nostras literas per duos annos a die date presentium computandos durare Volumus et non Ultra Datum In oppido metine del Campo die xxiij mensis octobris anno a nativitate domini millessimo quingentessimo tricessimo primo yo la Reyna»

### p40. ACA, Cancillería, reg. 3974

págs. 125-126. First written down in `corona-aragon-cautivos-08/report.md`.

«Veridica Informacione coram maiestate nostra seu In sacro regio consilio exibita per dilectum nostrum dominicum de ordis vicinum ville de ordis pauperis et miserabilis persone Intelleximus quod cum ipse et gondisalvus de ordis eius frater et alie persone navigarent a Civitate barchinone et portarent quasdam municiones et alia victui necessaria ad Civitatem de oran fuerunt per sarracenos christiane fidei Inimicos capti et In miseram servitutem ducti In qua per varios casus et rerum discrimina multa per septem annorum espacium detenti fuerunt et tandem deo auxiliante opera Cuiusdam mercatoris fuerunt precio Centum unciarum argenti redempti dicto eius fratre In misera Captivitate relicto pro quo redimendo alias Centum argenti uncias et unam mulam solvere pollicitus est Et cum ipsi sint pauperes [...] Has autem nostras literas per duos annos a die date presencium computandos durare volumus et non ultra Datum In Civitate Abule die xx mensis augusti anno a nativitate domini M D xxxj yo la reyna»

### p41. ACA, Cancillería, reg. 3974

págs. 219-221. First written down in `corona-aragon-cautivos-09/report.md`.

«Veridica Informatione coram maiestate nostra seu In sacro regio consilio exhibita et lacrimose presentata per didacum fernandez civitatis hispalis vicinum Intelleximus quod Cum quidam frater suus presbiter et eius filius Romam Iter facerent fuerunt a perfidis hostibus capti et ad regnum de fez ducti ibique per triennium detenti et de presenti detinentur famem sitim frigus et alia dura tormenta pro dei servicio sustinendo et christiane religionis observatione pasciendo Et cum precium eorum redemptionis Joannes baudin(?) mercator Januensis composuerit cum dictis perfidis In trecentum et quinquaginta argenti uncijs In obsides quarum In eadem captione relictis(?) et nulla habeant bona [...] Nos vero volentes tam sancti et pij opperis participes esse supplicationi predicte duximus annuendum [...] ab Ingressu(?) regie Indignationis et Ire peneque florenorum auri aragonum mille Regijs Inferendorum erarijs [...] Has autem nostras litteras per duos annos a die date presencium earum computandos durare volumus et non ultra Datum In oppido de occanya die decima mensis februarij anno a nativitate domini M D xxxj yo la Reyna»

### p42. ACA, Cancillería, reg. 3978

pág. 245. First written down in `corona-aragon-moriscos-03/report.md`.

«hecho este acto viniendosse el dicho notario par su casa le salliero(n) al Camino los vezinos del dicho lugar de villafeliche a rrepique de Campana y diz q(ue) detuuiero(n) al dicho notario hasta q(ue) descendio de la fortaleza del dicho lugar Augostin cormano alcayde de aquella El qual diz que con palabras de amenazas apremio el dicho notario a que se appartasse de los auctos y citacio(n) q(ue) hauia hecho [...] ellos recorriero(n) al vicario gen(er)al de çaragoça el qual luego absoluio al dicho notario del Juramento q(ue) hauia hecho»

### p43. ACA, Cancillería, reg. 3994

pág. 242. First written down in `corona-aragon-moriscos-01/report.md`.

«Por parte de Antonio Miguel ferran scriuano de mandamiento nos ha sido fecha relacio(n) dizie(n)do q(ue) el emperador y rey mi señor el año Mil quinientos treynta y tres stando en Monço(n) a diez y ocho de dezie(m)bre atte(n)dido lo mucho y bien q(ue) hauia seruido le hizo gracia y merced de ciento y Cinque(n)ta ducados de oro por vna vez sobre los bienes de nueuos co(n)uertidos de Alzira [...] le hizo co(n)signacio(n) de ciento sete(n)ta y cinco libras q(ue) vn valero de Alzira quedaua deudor del precio de vna heredad de moriscos y querie(n)do executar y effectuar aquella el dicho ferran hallo q(ue) su M(agesta)d tenia hecha merced d(e)llas dichas ciento setenta y Cinco libras alos frayles de sancta barbara q(ue) son d(e)lla orden de sanct fra(n)cisco d(e)lla dicha villa»

### p44. ACA, Cancillería, reg. 4006

pág. 204. First written down in `corona-aragon-moriscos-03/report.md`.

«Nos don Carlos etc. Como alos principes christianos pertenezca y seamos obligados a tener muy gran cuydado en que sus subditos biuan xp(ist)ianamente y los que nuebamente son a la sancta fe de Jesu xp(ist)o convertidos [...] sean en aquella enseñados y dotrinados [...] considerado las muchas letras virtudes buena fama dotrina y vida de vos el deuoto religioso y bien amado de su mag(esta)d fray luys steuan maestro en sacra theologia dela orden delos menores del glorioso sanct francisco»

### p45. ACA, Cancillería, reg. 4018

pág. 318. First written down in `corona-aragon-ciutadella-1558-01/report.md`.

«Por parte de mosse(n) nicolao Calderer clerigo vezino de Ciudadela dela ysla de menorca nos ha fecho entender q(ue) por muerte de Ju(an) morta sta vaca la ataraçana de Ciudadella y vna casilla y huerta con salario de cinco ducados cada año […] suplicandonos muy humilme(n)te fuessemos seruida hazerle m(erce)d della […] attento lo mucho q(ue) ha perdido en la presa de Ciudadela y el poco remedio q(ue) tiene pa sustentarse»

### p46. ACA, Cancillería, reg. 4018

pág. 277. First written down in `corona-aragon-ciutadella-1558-01/report.md`.

«hauiendonos hecho entender mosse(n) Antonio tica clerigo natural dela villa de Ciutadela q(ue) entre los catiuos y presa q(ue) los turcos lleuaro(n) de aquella villa fuero(n) onze p(er)sonas deudos suyos entre madre y dos hermanas y siete entre sobrinos y sobrinas de pequeña hedad y q(ue) el tambie(n) se hauia hallado en dicha refriega de q(ue) salio malame(n)te herido y q(ue) no tenia con que poder rescatar las d(ic)has onze p(er)sonas supplicandonos le hiziessemos m(erce)d de quatro franceses q(ue) esta(n) presos en esse reyno y biue(n) a costas de su m(ajesta)t pa q(ue) lo procedido dellos sirua p(ar)a el dicho rescate / Nos attendido q(ue) delos d(ic)hos quatro franceses hauemos hecho m(erce)d ala muger y hijos de bartholome arguimbau regente la gouernacio(n) q(ue) fue de aquella ysla para su rescate y dela p(er)sona del Capita(n) del galeon frances y de otro q(ue) al visorey desse Reyno parezca / queriendo beneficar los deudos del d(ic)ho sup(plican)te pa q(ue) pueda(n) salir de Catiuerio y dela misera seruidumbre en q(ue) esta(n)»

### p47. ACA, Cancillería, reg. 4018

pág. 321. First written down in `corona-aragon-ciutadella-1558-01/report.md`.

«nos ha sido Jmbiado por sindico mossen nicolao calderer clerigo y beneficiado»

### p48. ACA, Cancillería, reg. 4019

pág. 131. First written down in `corona-aragon-ciutadella-1558-01/report.md`.

«In expugnatione oppidi Ciutadellæ Insulæ minoricaru(m) anno præterito facto per turcas […] Inter alios quos secum captiuos adduxerunt fuit Joannes Martorell de totlluch qui porteriam regiam gubernationis Minoricarum obtinebat»

### p49. ACA, Cancillería, reg. 4019

pág. 132. First written down in `corona-aragon-ciutadella-1558-01/report.md`.

«Sed prædictus Joannes Martorell de Totlluc qui captiuus apud turcas existit pro cuius redemptione tu fidelis regius Antonius Joannes Morla Ciuitatis Majoricarum promisisti dare et deposuisti sexaginta quinque scutos auri»

### p50. ACA, Consejo de Aragón, Legajos, 0031, nº 265

img 1. First written down in `chuetas-economia/poder-y-dinero.md`.

«El Consejo da cuenta al rey de las instancias que hace el condestable Colonna, virrey de Aragón, para que el sueldo de aquellos cargos y el de la guarda se le consigne en los bienes confiscados por la Inquisición de Mallorca»

### p51. ACA, Real Patrimonio, BGRP, Procesos, 1798, nº 5, G

catálogo. First written down in `quincalleros-pares-23/report.md`.

«Autos sobre establecimiento solicitado por Antonio Larrosa, quincallero, vecino de Barcelona, de poder instalar su casa en una barraca que posee en el Born, en Barcelona»

### p52. AGI, Contratación, 489B, N.1, R.8

img 1-5. First written down in `medicina-hospitales/indias.md`.

«Catalina Basquez, muger soltera, como madre legitima de Juan, Fran(cis)co y Lucas de Barrionuevo, mis hijos y de Fran(cis)co de Barrionuevo su padre, paresco ante v.m. y digo que yo tengo puesta demanda a los bienes de Fran(cis)co de Barrionuevo por pertenecerles a los d(ic)hos mis hijos y no tener, como no tienen, otros herederos […] y agora a benido a mi noticia que el d(ic)ho Barrionuevo, en la ciudad de Guatemala donde estava loco, murio y paso desta presente vida abintestato por no tener juizio natural para poder testar, atento a lo qual los d(ic)hos mis hijos y del d(ic)ho Fran(cis)co de Barrionuevo son sus ligitimos herederos»

### p53. AGI, Indiferente, 422, L.16

f. 43v. First written down in `medicina-hospitales/indias.md`.

«a Juan de Vargas de la capitania de don Francisco Osorio»

### p54. AGI, JUSTICIA, 713, N.3

img 18-19. First written down in `indias-expediciones/refutacion-ola3-plata.md`.

«Antonio Ponçe alguazil»

### p55. AGI, PATRONATO, 38, R.11

img 30-31. First written down in `indias-expediciones/refutacion-ola3-filipinas.md`.

«Juan de Lasalde, esclavo negro»

### p56. AGI, Ultramar, 496, N.57

imagen 15 (f. 569r). First written down in `quincalleros-pares-23/report.md`.

«En veinte y nueve Abril de mil setecientos noventa y tres Yo el infro Rector dela Ygla Parral de Nuestra Señora dela Asuncion del Lugar de Bellcayre, con sus anexas de Filella y Penal, Obispado de Urgel; bautizé solemnem.te segun rito y forma de Ntra S.ta Madre la Ygla a las seis y media detarde poco mas ó menos á Pablo, Santiago, Julian Segalás, hijo legitimo y natural de Pablo Segalás, y Antonia Batallé conyuges Labradores y vecinos del pnte lugar de Bellcayre, el que nació á las ocho dela tarde del dia veinte y siete de dho Mes y año: Fueron Padrinos Joseph Batallé natural del presente lugar Obispado de Urgel y Maria Paula Simó natural de Mullerusa Obispado de Solsona.»

### p57. AGI, Ultramar, 496, N.57

imagen 17 (f. 570r). First written down in `quincalleros-pares-23/report.md`.

«Pablo Segalás y Bataller, natural de Bellcaire, en el obispado de Urgel, y vecino de Mataró, en Cataluña, quincallero, hijo de Pablo Segalás y de Antonia Bataller, y casado con Cayetana Macaya, natural de Mataró, hija de Francisco de Asís Macaya y de Serafina Rodón, solicita licencia para pasar a San Juan de Puerto Rico en compañía de su esposa y su pequeño hijo, Antonio Sagalas, natura [so written] también de Mataró, a recoger intereses propios y a continuar el comercio en dicha ciudad (1829-09-19).»

### p58. AGI, Ultramar, 496, N.57

imagen 5 (f. 564r). First written down in `quincalleros-pares-23/report.md`.

«Puerto-Rico. Consejo. Lic.a de emb.e Pablo Segalás y Bataller, nat.l de la Villa de Bellcayre, y vecino de Mataró. Pide licencia de embarque a Puerto-Rico, llevando en su compañía a su muger, Cayetana Macaya, y un hijo de dos años y medio, llamado Antonio, para recoger intereses propios, y continuar el comercio. Presenta los documentos correspond.s con atestados de buena conducta moral y politica. Y lo remite con su apoyo el Juez de Arribadas de Barcelona.»

### p59. AGI, Ultramar, 496, N.57

imagen 17 (f. 570r). First written down in `quincalleros-pares-23/report.md`.

«fue bautizada, Catalina, Cayetana, Coloma, (nacida el mismo dia) hija L. de Fran.co de Asis Macaya Comerciante y de Serafina Rodon Consortes naturales de Mataró. Y que sus Padrinos fueron Jose Rodon y Catalina consorte de Joaquin Ferrer.»

### p60. AGI, Ultramar, 496, N.57

imagen 21 (f. 572r). First written down in `quincalleros-pares-23/report.md`.

«fue bautizado, Antonio, Pedro, Thomas, (nacido el dia antes) hijo L. de Pablo Sagalás Comerciente nat.l de Bellcayre Obispado de Urgel, y de Cayetana Macaya Consortes nat.l de Mataró. Y que sus Padrinos fueron D.n Antonio Malgá Sirajano y Serafina Viuda de Fran.co de Asis Macaya.»

### p61. AGI, Ultramar, 496, N.57

imagen 15 (f. 569r). First written down in `quincalleros-pares-23/report.md`.

«y de los testigos D.n Antonio Malga Sirajano y Fulgencio Estrach, fueron desposados Pablo Sagalás Comerciante hijo L. de Pablo y de Antonia Batallér Consortes nat.s de Bellcayre Obispado de Urgel, de una parte; y de la otra Cayetana Macaya Soltera hija L. de Fran.co de Asis y de Serafina Rodon»

### p62. AGS, CCA, CED, 160

img. 325. First written down in `itinerantes/farandula.md`.

«Maximiliano Milalino [?], representante»

### p63. AGS, RGS, 1495-04, 241

no page. First written down in `mujeres/refuta-guiera.md`.

«doña Beatriz [tachado] Guyera beata»

### p64. AGS, RGS, 1501-02, 48

imagen 1. First written down in `pares-imagenes-05/report.md`.

«Al corregidor de Salamanca, a petición del bachiller de San Vicente, procurador fiscal, para que haga información de cómo el año anterior ciertos religiosos cuestores de la orden de San Antón predicaron y echaron en el obispado de Coria 10.000 maravedís de bulas, sin tener licencia para ello, habiendo recaudado dicha cantidad, y retenga dicho montante, depositándolo ante escribano público en persona llana y abonada de manera que quede inmovilizado. - Conde de Cabra»

### p65. AGS, RGS, 1508-06, 402

no page. First written down in `moriscos-conversos-leprosos/leprosos.md`.

«...que'l comendador Rodrigo Maldonado n(uest)ro cronista[?] mayoral de la n(uest)ra casa de Sant Lazaro que es çerca e fuera de la d(ic)ha çibdad de Sevilla nos fizo relaçion por sy e en nonbre de los enfermos de la d(ic)ha casa...»

### p66. AGS, RGS, 1513-07, 456

no page. First written down in `esclavitud-africanos/rgs.md`.

«Esecutoria para Antonio loro sobre su libertad.»

### p67. AGS, RGS, 1513-09, 82

no page. First written down in `moriscos-conversos-leprosos/mala-sangre.md`.

«[...] Sepades que Menen Coque, vecino de la villa de Cangas, ques en las quatro sacadas del dicho mi prinçipado, por sy e en nombre de Di(eg)o [?] Melendez de Cangas e de G(arcí)a [?] de Fuentes e de Al(ons)o Menendez de Syerra e de Ju(an) R(odrígue)z [?] e de Juan Mynz [?] fijo de Ju(an) Mallo e de Myn [?] Mallo e de otros vecinos del dicho conçejo e de otros vaqueros e labradores vecinos de los conçejos de Valdes e de Tineo e del coto de Corias, me fizo relaçion por su petiçion diziendo que en los dichos conçejos e su tierra e comarcas se fazen a el e a los dichos sus partes muchos robos e fuerças e cohechos por muchos naturales e comarcanos de la dicha tierra que andan absentados por miedo de la justiçia e por otros respetos [?], viniendo como diz que vienen de diez en diez muchas vezes por las moradas e cavañas donde biven e estan los dichos vaqueros e labradores e vecinos llanos de la dicha tierra, armados despadas, broqueles, lanças e vallestas e otras diversas armas, e les piden»

### p68. AGS, RGS, LEG, 149102, 96

img 1. First written down in `canarias-gomeros-01/report.md`.

«el gouernador Pedro de Vera fisyera vna armada para yr a la ysla de Tenerife»

### p69. AHN, CONSEJOS, 5552, Exp.33

img 14-16. First written down in `guerras-bandolerismo/refutacion/coin-1785.md`.

«Señor. / D.n Juan Antonio Lopez Altamirano Governador de las salas del Crimen de la R.l Chanz.a que reside en la Ciud.d de Gran.da en execucion, y cumplimiento de la orden que se le ha comunicado por d.n Pedro Escolano de Arrieta Ess.no de Camara, y de Govierno su fha. en Mad.d a 4 [?] de Febrero proximo pasado, reducida a que d.n Antonio de Anguiozar, y Velasco Correx.or de Coin ha pedido lisencia al Consejo p.a imprimir vna relacion de los Lances que le han ocurrido con vnos Vandoleros en su Corregimiento, y en su vista haver acordado ese supremo Tribunal se le remita original p.a que cotexandola con las Causas que se hubiesen pasado a las salas del Crimen informe por mano del mismo Ess.no; Hase presente à Vra. Mag.d con el mas profundo respeto q.e haviendose asi executado, y colacionadose con los Autos que existen en las mismas salas, con la puntualidad, y exactitud correspondiente, se encuentra estàr conforme en vn todo con d(ic)hos. Autos, que por hallarse en su-»

### p70. AHN, CONSEJOS, 7100, Exp.38

img 84, f. 39v. First written down in `economia-local/concejos-gremios.md`.

«en casa de dho Maiordomo Joseph de la Rosa»

### p71. AHN, Consejos, 31297, Exp.33

catálogo. First written down in `quincalleros-pares-23/report.md`.

«Juan Francisco Trenque y Juan Antonio Laporta, vidriero y quincallero respectivamente, sobre que se libre despacho auxiliatorio o pasaporte para poder ir de unos pueblos a otros. Madrid»

### p72. AHN, Consejos, L.1405, Exp.158

imágenes 2-3 (f. 457). First written down in `presas-madrid-24/report.md`.

«Haviendome constituido en la mañana de este dia en el R.l Hospital de la Pasion de esta Corte comprendido en la demarcacion del Quartel de Abapies que interinamente despacho con motibo de haverse dign.do S M asistir ala Solemne funcion de Administrar el Sagrado pan Eucaristico alas enfermas en cumplim.to del precepto anual y visitar la Sala de Presas; ha tenido abien indultar á Nicasia Ribera natur.l de esta Corte á disposicion del S.r Alcalde de Casa y Corte D.n Fran.co Alfonso Tuero, á Maria Garcia Concepcion que igualmente lo está ála del señor D. Vicente Fita, y su Es.no Rafael Maroto, y en el dia segun se me ha inform.do existe su causa en poder del S.r Fiscal; haviendo asi mismo indultado S.M. á Ant.a Martinez natur.l dela V.a de Campo R.l la q.e no ha savido dar razon del S.r Juez ni Es.no de su Causa; quedando á mi cargo aberiguar el que ha entendido en la forma.n dela misma y motibo por que sela destinó al R.l Hospicio de esta Corte; todo lo que pongo en noticia de V S p.a su intelig.a y ef.s combeni.es Dios gue á V S m.s a.s Madrid 27 de Marzo de 1815. Ramon Satué. S.r Governador dela Sala»

### p73. AHN, Consejos, L.1405, Exp.158

imagen 1. First written down in `presas-madrid-24/report.md`.

«Hosp.l Gral. N.o 270. 1815. Oficio del S.r Al.e D. Ramon Satue manifestando haber indultado S.M. á varias presas q.e se hallaban en el Hospital Gral con motivo de haber asistido á suministrar el Beatico á los enfermos.»

### p74. AHN, Consejos, L.1409, Exp.73

imagen 19 (f. 726v). First written down in `presas-madrid-24/report.md`.

«Fr. Gonzalo Ximenez Prior»

### p75. AHN, INQUISICIÓN,3735,Exp.69

catálogo. First written down in `gitanos-1684-1816-01/report.md`.

«Alegación fiscal del proceso de fe de Juana Trujillo, natural de Fiñana y José Maldonado, natural de Gabia la Grande, gitanos, seguido en el Tribunal de la Inquisición de Córdoba, por hechos sacrílegos.»

### p76. AHN, INQUISICIÓN,3735,Exp.69

img 1. First written down in `gitanos-1684-1816-01/report.md`.

«El Inq.or Fiscal de Cordova c.a Juana Truxillo, y Jph Maldonado Gitanos, naturales aquella del Lugar de Fiñana Obpdo de Guadix, y este de Gavia la Grande junto à Granada: Por hechos sacrilegos, y de supersticion heretical: Calificados estos assi, y los reos sospechosos de vehementi; vienen votados à prision en Carceles secretas, y q.e se les siga causa hasta difinitiva. Para inteligencia de estas causas es de advertir: Que el S.I. estando en Baeza remitió al Trib.l con fha de 14. de Agosto de 1783. un testimonio de la Causa q.e estaba sig.do contra estos reos, principiada por el Prior de la Guardia y continuada por S.I., comprensivo de una Sum.a Informacion de testigos, de cuyas declaraciones resulta, q.e segun las acciones q.e observaron à dha Juana Truxillo en la mañana de 10. de Junio de 1781. acabando de recibir la Comunion y no estando en aiunas segun un testigo en la Igl.a del Conv.to de Predicadores de la Villa de la Guardia, havia vehementes sospechas de haverse sacado la Sagrada forma de la boca; en cuya consequencia persiguieron y pusieron presos à dhos reos; y aunq.e se hizo un reconocim.to exacto de sus ropas y personas, no se encontrô la sagrada forma: Pero tomada la confesion à los reos por S.I. mismo (à cuio fin fuè à dha Villa) declaró dha Juana Truxillo, ser natural de Fiñana edad 20. años, aunq.e por sus trabajos representaba mas de 40. y que se hallaba tres años ha casada con el reo al uso de Gitanos, cuya formula se reduxo à q.e sin asistencia de Parroco, en un campo donde se hallaban 4. gitanos, y 4. gitanas registraron y reconocieron à la depon.te p.a declararla por doncella; y luego la vendaron los ojos, y la dixeron se dieran las manos como matrimonio, diciendose mutuam.te yo te recibo por esposo, yo te recibo por muger. Preguntada por S.I. si despues de haver comulgado hizo alg.as acciones por las que pudiesen presumir las gentes haverse sacado de la boca la sagrada forma, respondiô: Que no hav.do cumplido el año anterior con el pre-»

### p77. AHN, Inquisición, 1709, Exp.3

ff. 6v-9r. First written down in `chuetas/ahn-xuetes.md`.

«Nicolas Vuils de nacion Ingles, capitan del navio, llamado el [C]erne [?]»

### p78. AHN, Inquisición, 1710, Exp.15

ff. 43-44. First written down in `chuetas/ahn-xuetes.md`.

«fue casado con Francisca Marcera, y Cataña [?], natural de la Villa de Soller, es difunta, y no tienen ningun hijo»

### p79. AHN, Inquisición, 1710, Exp.6

img 230. First written down in `chuetas/ahn-procesos-mujeres.md`.

«Mariana Cortés viuda de Agustín Cortés mayor»

### p80. AHN, Inquisición, 3727, Exp.32

catálogo. First written down in `pares-imagenes-03/report.md`.

«Alegación fiscal del proceso de fe de Teresa de Jesús, esclava negra, natural de las Indias, residente en Madrid, seguido en el Tribunal de la Inquisición de Corte, por sospechas de pacto con el demonio.»

### p81. AHN, Inquisición, 3732, Exp.55

img 1. First written down in `inquisicion-vidas/refutacion/hermanas-fernandez.md`.

«... contra Maria Fr(nand)ez, Gimenez natural, y vecina de d(ic)ha ciudad de 55 años. Relapsia en el mahom(etis)mo. Se supone q(ue) esta reo siendo de 22 años, y soltera, fue presa en carceles secretas [...] por culpas de mahometismo [...] à 22 de Febrero de 1729 se voto à q(ue) en auto publico de fee, ò en una Iglesia estando en forma de penitente con sanbenito de dos aspas, se la leiesse su sentencia con meritos, abjurasse formalm(en)te sus errores, fuesse reconciliada en forma con confis(caci)on de bienes, habito, y carcel por un año, y cumplido desterrada de Granada, y Madrid corte de S.M. ocho leguas en contorno por [borrón] años, y encargada à un calificador, ò persona docta [...] Egecutose esta sentencia d(ic)ho año.»

### p82. AHN, Inquisición, 3733, Exp.113

catálogo. First written down in `pares-imagenes-04/report.md`.

«Alegación fiscal del proceso de fe de Juan Esteban de la Cruz, vagabundo, mulato, natural de Carmona, seguido en el Tribunal de la Inquisición de Logroño, por blasfemo y renegado.»

### p83. AHN, Inquisición, 45, Exp.11

imgs. 6-7 y 12. First written down in `itinerantes/refutacion/ciego-buhoneros.md`.

«Ill(ustr)es señores: Pedro de Rribas francés digo q(ue) yo me bine a deferir ante b(uest)ras m(erce)des de my culpa y me mandaron dar en fiado. Porque Pedro Liber, peynero, vezino desta cibdad, me tiene my hazienda enbarazada y yo no la puedo bender syno se me da, por tanto a b(uest)ras m(erce)des pido y suplico dos cosas: una, q(ue) se me dé licencia por dos meses, q(ue) an de ser[?] [...] de jullio y agosto, para poder hallarme en la feria de Alcalá de Henares y en otras, y q(ue) para este efecto se me desembargue my hazienda para q(ue) yo pueda disponer della y benir ante b(uest)ras m(erce)des a tiempo q(ue) my negocio se pueda despachar; la otra es q(ue) se me dé la d(ic)ha licencia debaxo de caución juratoria, porq(ue) no tengo ni puedo dar fiador q(ue) me fíe en la absencia de los d(ic)hos dos meses, y no llebando my hazienda no tengo en q(ue) entender ni q(ue) comer ni con q(ue) tratar; y soy de fiar porq(ue) a nuebe o diez años q(ue) yo rresido en España, y daré ynformación dello, y q(ue) soy ya tenydo como natural deste rreyno, en lo qual rrecibiré gran(d) m(erce)d [...] y pido justicia.»

### p84. AHN, Inquisición, 45, Exp.11

imgs. 10 y 14-15. First written down in `itinerantes/refutacion/ciego-buhoneros.md`.

«Pedro derribas, tratante en peynes, natural francés, residente en esta ciudad»

### p85. AHNOB (Archivo Histórico de la Nobleza), SANTA CRUZ, C.84, D.1

img 130. First written down in `economia-local/casas.md`.

«a Daniel de guante pintor ciento y ventisiete dus. 3.10. por su salario de catorze meses y medio que ha seruido en casa»

### p86. AHNOB (Archivo Histórico de la Nobleza), SANTA CRUZ, C.84, D.1

img 193. First written down in `economia-local/datos_casas.csv`.

«testamentario del soldado Estacio García»

### p87. AHPA, PRO,06136

f. 44. First written down in `itinerantes/saludadores.md`.

«Jacobe de Çubicarray saludador y residente y natural de la villa de Hellorrio»

### p88. AHPHuesca, protocolos de Jaca, 7907

ff. 41v-45r. First written down in `gitanos-siglo-xv-02/report.md`.

«Johan de la Sala, mercadero et ciudadano de la dita ciudat de Jacca»

### p89. ARCHV, Gobierno de la Sala del Crimen, caja 37,11

imagen 5 (f. 3). First written down in `presas-valladolid-25/report.md`.

«Castil Vela de Campos. Alfonsa Lopez Año de 1826. En 13 de Marzo de 1826 entró en esta Rl Casa G.a Alfonsa Lopez alias la Borrega de 33 años, estado viuda, nat.l de Castil Vela de Campos procesada sobre violenta muerte dada a su marido, por lo q.e se la sentenció a esta reclusion a Diez años con retencion, despues de haber presenciado la muerte q.e sufrió de horca Manuel de Abajo autor de la muerte dada a dho marido de aquella, cuya sentencia fue pronunciada en Rl auto 11 de Marzo de dho año.»

### p90. ARCHV, Gobierno de la Sala del Crimen, caja 37,11

catálogo. First written down in `presas-valladolid-25/report.md`.

«Expediente de indulto de María Josefa Hormaechea, vecina de Bermeo, presa por asesinato, María y Teresa de la Cruz, naturales de Peñaranda de Bracamonte, presas por asesinato, Alfonsa López, natural de Castil de Vela, presa por asesinato de su marido, Agustina Álvarez, natural de Callejo de Ordás, presa por robo e incendio de casas, y Serafina Larregui, natural de Arróniz, presa por asesinato de su marido, reclusas de la Casa Galera de Valladolid, de las penas y retención en que fueron sentenciadas»

### p91. ARCHV, Gobierno de la Sala del Crimen, caja 37,11

imagen 5 (f. 3). First written down in `presas-valladolid-25/report.md`.

«Señor. Maria Josefa Hormachea; Maria de la Cruz; Alfonsa Lopez; Teresa de la Cruz; y Agustina Alvarez; y Serafina Larregui [added above the line] Reclusas en la Rl Casa Galera de esta Ciudad de Valladolid P. A L. R. P. de V M llenas del mayor respeto y sumision esponen: q.e por sus delitos cometidos han sido sentenciadas a sufrir la pena de Diez años con retencion en esta Casa, llevando cumplidos algunas de las esponentes muy proximo el tiempo de fenecer los espresados Diez años: pero lo q.e mas las hace penosa su triste suerte es la de haberselas impuesto la interminable Sentencia de una retencion, sin limites. Solo le hallan no en los tribunales q.e las impusieron esta pena por haber concluido sus facultades al publicarse la sentencia, sino en la piedad del mejor de los Soberanos, cuya benignidad se estiende a mirar con compasion a sus Vasallos. En este Caso se encuentran las esponentes llenas de una confianza en la piedad de V. M, cuyos ejemplares En el Caso a q.e se refiere esta instancia han sido muchos y repetidos hechos de Vra Soberana Voluntad con otras reclusas de esta Casa. Las q.e esponen no se han atrevido a recurrir antes de ahora como las demas por el respeto q.e las causa y sentim.to en molestar a V M, pero guiadas de el impulso natural de mejorar de suerte algun dia se resuelben al fin á molestar Vra Rl Piedad, declarando ante el trono de V M. q.e los delitos cometidos y p.r q.e han sido sentenciadas constan a la par de sus males q.e la Ley se ha empleado justam.te sobre ellas; pero aun mismo tiempo conocen tambien q.e sus vidas y lo interminable de sus sentencias concluirán en sus prisiones sino hallan el alivio de alzarlas su retencion. Con este fin Señor recurren a la piedad de V M. Suplicando a V M se digne Compadecerse de las esponentes y perdonarlas la retencion despues q.e hayan cumplido las respectivas condenas de los Diez años en lo q.e recivirán un eterno agradecim.to de V R M. Dios nuestro S.r conserve la importante vida de V M. los años q.e le desean las esponentes p.a bien y felicidad de los Pueblos de su Monarquia. Rl Casa G.a de Vall.d 11 de Agosto de 1833. A ruego de las esponentes Maria De la Cruz»

### p92. ARCHV, Gobierno de la Sala del Crimen, caja 42,2

imagen 10 (f. 5v). First written down in `presas-valladolid-25/report.md`.

«D. Rafael Chapado Alcaide de la R.l Casa Galera»

### p93. ARCHV, Gobierno de la Sala del Crimen, caja 42,2

imagen 9 (f. 5). First written down in `presas-valladolid-25/report.md`.

«Declara comprendidas en la R.l orden de veinte y tres de Diciembre ultimo, y rebaja de seis meses q.e por ella se hace á las reclusas Maria Luisa Moreno, Ecequiela Prieto, Josefa Mendieta, Nicolasa de las Heras, Lucia Herrero, Fran.ca de la Yglesia, Agueda de Gamboa, Marcela Lopez, Antonia Martin, Catalina Hortelano, Agustina Yturrateguin, Rosa Ceron, Ambrosia Pineda, Eusebia de Cavero, Clara Lanvia, Petra Lopez, Rita Garcia, Fran.ca Portillo, Maria Encuntez, Maria Josefa de Anra, y Magdalena Vilbao: Hagan saber al Alcaide de la Casa Galera, á fin de q.e ponga en libertad á las cumplidas, y lo anote en el libro respecto á las demas q.e van expresadas. En relac.s Valladolid Enero veinte y dos [the day is blotted] de 1821»

### p94. ARCHV, JUSTICIA CONTEMPORÁNEA,CAJA 3496,15

catálogo. First written down in `quincalleros-pares-23/report.md`.

«Pleito de la justicia de Valladolid contra Francisco García, sargento retirado a dispersos en Palencia, por haber ocultado 4.000 reales que fueron robados a Manuel Pinto, arriero vecino de Astudillo, por parte de Juan García y su mujer María Salas, quincalleros vecinos de Palencia y familiares del acusado»

### p95. ARCHV, PL. CIVILES, LAPUERTA, CAJA 1670,3

catálogo. First written down in `quincalleros-pares-23/report.md`.

«Al demandado se le había embargado un caballo y su género de quincalla, para afrontar las diversas deudas pendientes entre las que estaban la del demandante pero tamibén [so written] otras deudas a favor de Marcos Rojo, vecino de Hacinas, y Antonio González Bermejo, vecino de Burgos»

### p96. ARCHV, PL. CIVILES, LAPUERTA, CAJA 1670,3

catálogo. First written down in `quincalleros-pares-23/report.md`.

«Pleito litigado por Andrés Velasco Lombillo, comerciante y vecino de Medina de Rioseco, con José Pérez, quincallero natural de Galicia, sobre su preferencia ante otros acreedores en el abono de un vale de 500 reales endosado al primero»

### p97. ARCHV, Registro de Ejecutorias, caja 1069,34

imgs. 8-9 y 12. First written down in `itinerantes/refutacion/ciego-vaqueros.md`.

«Andrés Rubio y Al(var)o Rubio baqueros e sus co(nsorte)s»

### p98. ARCHV, Registro de Ejecutorias, caja 1069,34

imgs. 2-3 y 40-41. First written down in `itinerantes/pastores.md`.

«[...] y condenamos a los dichos Juan Salgado e Domyngo Feyto y a todos los otros sus consortes baqueros a que los guarden e cunplan de aqui adelante, so las penas [...] contenydas en la hordenança del mariscal de Leon [...]»

### p99. ARCHV, Registro de Ejecutorias, caja 1282,7

img. 2. First written down in `itinerantes/refutacion/ciego-gitanos.md`.

«Pedro de Soto xitano y a otros sus consortes»

### p100. ARCHV, Registro de Ejecutorias, caja 1404,27

catálogo. First written down in `pares-imagenes-05/report.md`.

«Ejecutoria del pleito litigado por Juan Pérez de Granada, administrador de las alcabalas del rey en Toro (Zamora), con Melchor Díez, entallador, vecino de Toro (Zamora), sobre devolución del dinero que el segundo pagó por dos esclavos negros, uno de los cuáles estaba enfermo»

### p101. ARCHV, Registro de Ejecutorias, caja 1446,52

imgs. 2-3. First written down in `itinerantes/gitanos-viles.md`.

«Juan de la Sierra verdugo Palencia 1581»

### p102. ARCHV, Registro de Ejecutorias, caja 1563,12

catálogo. First written down in `vaqueiros-navia-03/report.md`.

«Ejecutoria del pleito litigado por Diego Álvarez Abella, vecino de Luarca (Asturias), con Diego López de Andes, alcalde del Concejo de Navia (Asturias), y Domingo Reduelo, vaquero, sobre pago a Domingo Reduelo de ciertas minas de escanda que se debían de cierto censo»

### p103. ARCHV, Registro de Ejecutorias, caja 1563,12

img. 5. First written down in `vaqueiros-navia-03/report.md`.

«Fernando Rriego[?] baquero»

### p104. ARCHV, Registro de Ejecutorias, caja 1563,12

img. 5. First written down in `vaqueiros-navia-03/report.md`.

«Rodrigo Rreduelo baquero»

### p105. ARCHV, Registro de Ejecutorias, caja 1563,12

img. 4. First written down in `vaqueiros-navia-03/report.md`.

«a vos Domingo Rreduelo baquero abitante en la aldea e braña de Busantiane jurisdiçión del conçejo de Navia questáis presente e a vuestra muger María Fernández»

### p106. ARCHV, Registro de Ejecutorias, caja 1573,61

img. 2. First written down in `vaqueiros-navia-03/report.md`.

«Domingo Rreduello vaquero vezino del conçejo de Cangas»

### p107. ARCHV, Registro de Ejecutorias, caja 1573,61

catálogo. First written down in `vaqueiros-navia-03/report.md`.

«Ejecutoria del pleito litigado por Gutierre de Miranda, vecino de Cangas de Narcea (Asturias), con Domingo Pérez Reduello, vaquero, vecino del concejo de Cangas de Narcea (Asturias), sobre la posesión de la braña de Busantiane, situada en el concejo de Navia, que se había vendido a Gutierre de Miranda»

### p108. ARCHV, Registro de Ejecutorias, caja 1599,12

img. 2 y 6. First written down in `vaqueiros-tineo-12/report.md`.

«en el pleito que es entre garcia menendez de paredes vecino de yerbo e diego garcia de muradas vecino de tremado y alonso menendez de yerbo todos vecinos de el concejo de tineo y alvar perez de espinaredo su procurador de la una parte y joan martinez vaquero estante en la brana de cerecedo e gaspar de balcaçar su procurador de la otra: fallamos que el licenciado rribadeneira alcalde mayor... en quanto confirmo la sentencia en primera ynstançia dada por juan de tineo... fue y es buena justa e derechamente dada... se la confirmamos y en todo lo demas en ella contenido la rrevocamos y la damos por ninguna»

### p109. ARCHV, Registro de Ejecutorias, caja 1599,12

img. 5. First written down in `vaqueiros-tineo-12/report.md`.

«fallo que la sentencia en este processo dada por juan de tineo juez que de la caussa conoscio con acuerdo de su assessor es buena justa y juridicamente dada, con que en lo que toca al termino de el buslon no paguen cosa alguna el dicho joan martinez e sus consortes y esto atento a que por el processo pareçe ser termino comun y poder pacer a rrexa e buelta y tener todos los demas aprobechamientos que los dichos garcia menendez y consortes»

### p110. ARCHV, Registro de Ejecutorias, caja 1599,12

img. 3. First written down in `vaqueiros-tineo-12/report.md`.

«los dichos maria rrubia e catalina muger de alonso feito e otros que serian vaqueros de alçada»

### p111. ARCHV, Registro de Ejecutorias, caja 1599,12

img. 5. First written down in `vaqueiros-tineo-12/report.md`.

«visto este processo que ante mi pende entre partes de la una garcia menendez de paredes e diego garcia de tremado actores querellantes, de la otra maria rruvia de cerecedo e mayor que fue de pedro cerecedo y juan martinez de cerecedo por si e maria rrubia e mayor muger que fue de pedro cerecedo e de alonso feito estantes e habitantes en la brana de cerecedo, rreos acusados»

### p112. ARCHV, Registro de Ejecutorias, caja 207,12

catálogo. First written down in `pares-imagenes-07/report.md`.

«Ejecutoria del pleito litigado por Juana de Toro, esclava, con Juana de Porras, vecinas de Toro, sobre el reconocimiento de la libertad otorgada a la primera por el testamento de Juan de Porras, padre de Juana de Porras»

### p113. ARCHV, Registro de Ejecutorias, caja 2395,30

img. 2 y 5. First written down in `vaqueiros-modreros-14/report.md`.

«domingo rrubio y juan de malleça salas, vecinos de la ciudad de obiedo y concejo de tineo»

### p114. ARCHV, Registro de Ejecutorias, caja 2755,102

imgs. 2-4. First written down in `itinerantes/refutacion/ciego-buhoneros.md`.

«P(edr)o Horssel [en otras líneas, Orssel], de nación francés, natural de la ciu(da)d de León de Francia»

### p115. ARCHV, Registro de Ejecutorias, caja 2755,102

img. 3. First written down in `itinerantes/refutacion/ciego-buhoneros.md`.

«[...] sobre raçón que los acussaron aber bendido y bender estanpas y otras pinturas en papel y luminadas que se acen y fabrican en los reynos estraños de Francia y otros, y otras cossas en el processo del d(ic)ho pleyto contenidas; por el qual parece q(ue) por el d(oct)or don Martín de Sierraalta, teniente de b(uest)ro correg(id)or de la ciu(da)d de Burgos, se procedió contra los d(ic)hos P(edr)o Orssel y Diego Bernaldel, porque estando proivido por mis leyes reales que no pudiessen contratar ni bender mercaderías que se acían y fabricaban en los d(ic)hos rreynos, en contabención de lo[?] [qual los su]ssod(ic)hos avían bendido y bendían las d(ic)has estanpas, que por ello fueron pressos los sussod(ic)hos y se les tomó sus confessiones, y se les secrestaron[?] y enbargaron todas las d(ic)has mercadería(s) de estanpas que llebaban y otros b(ien)es [...]»

### p116. ARCHV, Registro de Ejecutorias, caja 286,6

catálogo. First written down in `pares-imagenes-09/report.md`.

«Ejecutoria del pleito litigado por Gabriel de Malfelique o Benefique, esclavo, con Mosén Luis Sánchez, tesorero general del Rey Don Fernando, sobre la liberación del primero»

### p117. ARCHV, Registro de Ejecutorias, caja 3371,35

img. 2 y 17. First written down in `vaqueiros-somiedo-10/report.md`.

«Domingo Cano y otros consortes Baqueros de Alzada y Residentes en tiempo de verano en la braña de las zerezales»

### p118. ARCHV, Registro de Ejecutorias, caja 3371,35

img. 42. First written down in `vaqueiros-somiedo-10/report.md`.

«En el Pleyto que es entre los Vecinos de Villar de Vildes Conzejo de somiedo y Joseph Fernandez de la Llana su procurador de la una Parte, Domingo Cano Francisco Garrido, Roque Suarez, con los demas Baqueros de las Brañas, de las zerezales vildedo villarin y tresbellin y mas que han salido ha este pleyto, y Francisco Antonio Suarez su procurador de la otra: Fallamos atento los Autos y meritos de este Pleyto, que debemos de absolber y absolbemos a los referidos Baqueros delo contra ellos pedido, por parte de los dichos vecinos de villar de vildes para que en su razon no les pidan ni demanden, mas cosa Alguna, aora ni en tiempo Alguno ni por Alguna manera, y Declaramos Deber Pastar, en las Brañas sobre que ha sido y es este dicho Pleyto en la conformidad, que lo han executado hasta aqui y por falsas, y falsamente fabricadas las escrituras de que se ha hecho cotejo por los escribanos de camara las quales mandamos, que con esta nota se pongan en el Archivo, secreto, Y por lo que resulta contra Pedro Moran tuñon escribano, de Numero de dicho Conzejo sele multa en treinta Ducados vellon aplicados para la camara de su Magestad, y Gastos de justicia por mitad, y en veinte con la misma aplicacion a Don Joseph Albarez Quiñones»

### p119. ARCHV, Registro de Ejecutorias, caja 3371,35

img. 12. First written down in `vaqueiros-somiedo-09/report.md`.

«En la pola de sumiedo a postrero dia de el mes de septiembre de mill e quinientos e cinquenta e dos años estando en Reximiento los magnificos señores el Bachiller Miguel de Castro Alcalde maior e Fernando Arias de Sumiedo Juez e Diego Garcia de Saliencia e Arias Pelaez Rexidores e Pedro Diaz Personero... Primeramente ordeno el señor Alcalde maior Juntamente y con Acuerdo y conformidad de los dichos Juezes y rexidores... que de aqui adelante qualquier, o qualesquier Baqueros e otras personas que se dizen e Dixeron ser vecinos de el dicho Conzejo de sumiedo sean tenidos y obligados a hazer vezindad teniendo sus casas Pobladas con hixos e Muger y los que no estubieren todo el tiempo de cada un año en los Lugares y feligresias donde se dixeren ser vecinos e el que ansi no lo hiziere e se fuere de Yvierno fuera de dicho Conzejo que de verano no Goze de los herbajes e otros aprobechamientos que Gozan e Gozaran los otros vecinos que fincaren residentes en dicho Conzejo e mando el dicho señor Alcalde maior a los tales vecinos residentes e a los Juezes que son e fueren de el dicho conzejo de sumiedo no consientan ni den lugar a que los tales viandantes que no residieren y se salieren de el dicho conzejo como desuso ba dicho hentren ni gozen de los tales herbajes e aprovechamientos en que huviere enel dicho conzejo e [l]ugares donde los tales pretendieren ser vecinos so pena de Diez mill marabedis para la camara de su Magestad sino fuere por Arrendamiento que fagan con los tales Vecinos residentes en lo que con ellos fueren conzertados por lo qual los tales que se arrendaren depositen o den fianzas a vista de Dos personas que se llaman Diputados e que para ello sean nombrados por tales vecinos e residentes atento que la necesidad, que pareze hai en el dicho conzejo de los tales para romper las niebes y hazer otras vecindades que se requieren enel dicho conzejo que es tierra aspera e montañosa y en hazerse lo contrario redunda daño e perjuicio de los vecinos»

### p120. ARCHV, Registro de Ejecutorias, caja 3371,35

img. 4 y 6. First written down in `vaqueiros-somiedo-09/report.md`.

«dicho Francisco Lopez hera Baquero y que no tenia continua havitacion a que se satisfacia que el suso dicho y demas sus partes heran vecinos orixinarios y naturales de dicho lugar y por si y sus antepasados se hallaban en costumbre observada y guardada de Gozar de todas las preeminencias que en comun como vecinos devian de Gozar»

### p121. ARCHV, Registro de Ejecutorias, caja 3371,35

img. 25. First written down in `vaqueiros-somiedo-10/report.md`.

«en la Braña de las zerezales ... a trece Dias... dando buelta por las Cabañas de ella encontre a Juan Garrido y a Andres Cano asistentes y residentes en ella y preguntandoles por los demas vecinos que asisten en dicha braña Dixeron se hallan ausentes de ella y de este Conzejo unos en los Reinos de castilla a las Siegas de Yerba y otros alo trajineria de Arrieros y otros en las Marinas de este principado a vender vino y exercizio de Arrieros y encontrando a Margarita Garrido viuda y preguntandole por Domingo de castro su ixo y asistente en dicha Braña Dixo se halla en las Marinas de este principado, y pasando ala cavaña de morada de Domingo Garcia en la que halle ha la que Dixo llamarse Maria Fernandez su Muger a quien pregunte por dicho su marido Dixo se halla en las Marinas de este principado a vender vino y luego incontinenti pase a otra Cabaña que se dize ser de Francisco Anton en la que halle a Angela Garcia la que se dize ser su Muger y preguntandole por dicho su marido Dixo se hallaba en las siegas en el Conzejo de Laciana»

### p122. ARCHV, Registro de Ejecutorias, caja 3371,35

img. 8. First written down in `vaqueiros-somiedo-09/report.md`.

«vio y sabe que antes el dicho Francisco Lopez, y Bartholome Loy[=Lopez?], pedro Lopez sus hermanos y Alonso Lopez su padre de ellos y thomas Rodriguez Silban y a pedro Longuete[?] y otros mas los quales pagavan las yerbas que pastaban sus Ganados en este dicho Lugar de el valle y lo prozedido de ellos lo aplicaban los vecinos para la zera de la fabrica... conforme constara de los livros y quentas de las fabricas»

### p123. ARCHV, Registro de Ejecutorias, caja 3458,23

img. 46. First written down in `vaqueiros-lavio-06/report.md`.

«contra Antonio Garcia vecino de Brañacivil en dha parroquia por la inobediencia que resulta; que dhos Brañeros no impidan ni perturven»

### p124. ARCHV, Registro de Ejecutorias, caja 37,5

imagen 4. First written down in `pares-imagenes-01/report.md`.

«Los liçençiados de Chinchilla e el dottor Martin de Avila, oydores, e el liçençiado de [...] e Palençia e [...], alcaldes. Escrivano [...]»

### p125. ARCHV, Registro de Ejecutorias, caja 37,5

imagen 4. First written down in `pares-imagenes-01/report.md`.

«por ello. E otrosy que lo devian condepnar e condepnaron mas en las costas derechamente fechas en el dicho proçeso por parte dela dicha Misol, la tasaçion delas quales reservaron en sy. E por su sentençia difinitiva juzgando asy lo pronunçiaron e mandaron. Dela qual dicha sentençia rabi Ça de Valladolid, judio, dicho como padre legitimo que se dixo del dicho rabi Jato su hijo menor, que dixo que hera de hedad de veynte e çinco[?] años, e por su propio derecho e ynterese, e como su escusador e defensor e allegador de cabsas de su absençia, e como uno del pueblo, e en aquella mejor via, manera e forma que de derecho devia, suplico dela dicha sentençia e espremio çiertos agravios [llamada al margen] segund mas largamente lo dixo por la dicha suplicaçion que ante los dichos nuestros alcaldes presento. E despues el dicho rabi Ça paresçio ante el nuestro presidente e oydores dela nuestra abdiençia e dixo que les fazia saber que los liçençiados de Villena[?] e de Palençia, nuestros alcaldes, por el avian seydo recusados e por sospechosos enel dicho pleito e cabsa, e con la dicha recusaçion [...] les pidio mandasen proveer de oydores que para ver la dicha cabsa se juntasen con los dichos nuestros alcaldes. E por el dicho nuestro presidente e oydores fue proveydo que el dottor Martin de Avila e el liçençiado Gonçalo[?] [...] de Chinchilla, nuestros oydores, viesen»

### p126. ARCHV, Registro de Ejecutorias, caja 380,53

img 2-3. First written down in `mujeres/refuta-valladolid.md`.

«catalina sanches valençiana e ana de rojas e beatris alvares [tachado: e ynes gomes(?) e catalina de medrano e la gallega(?)] mugeres enamoradas que biben en la ronda de santesteban»

### p127. ARCHV, Registro de Ejecutorias, caja 3914,24

img. 15. First written down in `vaqueiros-lindes-07/report.md`.

«a Juan Mayo vecino de la Braña de Folgueras del Rio Parroquia de Narabal Concejo de Tineo»

### p128. ARCHV, Registro de Ejecutorias, caja 3914,24

img. 14. First written down in `vaqueiros-lindes-07/report.md`.

«concede en arriendo a Manuel Berdasco vecino del Pueblo de Braña de Rioseco Parroquia de San Salbador de la Montaña de Rionegro Concejo de Valdes»

### p129. ARCHV, Registro de Ejecutorias, caja 3914,24

img. 30. First written down in `vaqueiros-lindes-07/report.md`.

«da y concede en arriendo a Pedro Lopez, a Domingo Arias, y a Juan Corral, vecinos de la Braña de las Lindes, de la Parroquia de Civea de este Concejo para si, y sus compañeros»

### p130. ARCHV, Registro de Ejecutorias, caja 841,40

catálogo. First written down in `pares-imagenes-09/report.md`.

«Ejecutoria del pleito litigado por Juan Bautista Cocón como curador de Francisco Ruiz, menor, esclavo de Diego López Ruiz, difunto, con Diego Flórez y Hernando de Moreruela, estantes en la corte, sobre reclamación de su libertad y del dinero suficiente para aprender un oficio»

### p131. ARCHV, Registro de Ejecutorias, caja 890,73

imgs. 4-5 y 12. First written down in `itinerantes/refutacion/ciego-vaqueros.md`.

«Pedro Garrido, vaquero estante en la braña de Silva Mayor»

### p132. ARCHV, Registro de Ejecutorias, caja 940,22

img. 2. First written down in `vaqueiros-fontes-19/report.md`.

«Don Phelipe ... Sepades que pleito paso y se trato en la mi corte e chançilleria ante el mi presidente e oydores ... el qual ante ellos vino en grado de apelaçion de ante el liçençiado Gumyel theniente de corregidor en el prinçipado de las Asturias de Obiedo, y hera el dicho pleito entre Hernan Garçia de Doriga vezino del conçejo de Salas e su procurador de la una parte y Hernand Alvarez del Teral e Diego Martinez e Pedro Lopez de la Mortera y los otros sus consortes contenidos en las escripturas de poderes ... sobre razon que pareçe que en la çiudad de Obiedo a çinco dias del mes de nobienbre del año pasado de mill e quinientos e çinquenta e seis años ante el liçençiado»

### p133. ARCHV, Registro de Ejecutorias, caja 940,22

img. 6. First written down in `vaqueiros-fontes-19/report.md`.

«Hernan Cuerbo de Santiso y Fernan Albarez del Teral y Pedro Albarez de los Sotillos el viejo e Pero Albarez hijo de Rrayon y Pedro Mendez e Diego Martinez y Fernan Diez y Alonso Xuarez de Vexiga e Alonso hijo del mudo e Bernaldo de Valles e Pedro de Valles y Alonso Rrodriguez de Santiso y Pero Lopez de la Quintana e Juan su hijo e Alonso Garçia de Rribon e Fernando fixo de Hernan Garçia de Rribon e Juan el Torruco[?] e Juan de Rribon hijo de Gonçalo de Rribon e Diego Fernandez de Villa e Domingo de Pumarin e Juan de Fuexo e Juan Garçia de Villa e Juan hijo de Juan de Diego Alonso y Sancho Fernandez del Otero e Symon del Otero e Alonso de la Callesa de Santiso e Menendo del Otero e Juan su hijo e Juan hijo de Diego del Otero e Diego de la Mortera e Juan su hermano e Alonso Hernandez de la Mortera e Domingo e Juan hijo de Pedro Suarez e Pero Lopez e Juan del Casorio e Bernaldo de la Mortera vezinos de la feligresia de Santiso del conçejo de Grado ... y Hernando Garçia de la Doriga vezino del conçejo de Salas ... que pareçe que a treinta dias del mes de julio del año que paso de mill e quinientos y quarenta e nueve años ante el dicho theniente pareçio Luis Fernandez de Grado vezino del conçejo de Grado e presento un escripto de demanda e querella en que dixo que como mejor podia se querellava criminalmente de Pedro Rodriguez de la Mortera e de Domingo de la Mortera e de Alonso Suarez de la»

### p134. ARCHV, SALAS,CAJA 1725,2

catálogo. First written down in `quincalleros-pares-23/report.md`.

«Causa de ofico [so written] de la justicia de Astorga (León) contra José de Haro Arriaga, librero y quincallero, vecino que fue de Estremoz, Vila Viçosa y Évora, todos de Portugal, y su mujer María Teresa Arsbet Reinarte, natural de un lugar cercano a Orense, hija de Federico Arsbet e Isabel Reinarte, vecinos de Lisboa (Portugal), y contra su criado Antonio Hilario de Medina, natural de Bilbao (Vizcaya), por ser sospechosos de mal vivir»

### p135. ARCHV, SALAS,CAJA 79,2

catálogo. First written down in `quincalleros-pares-23/report.md`.

«Pleito de la justicia de Fuentes de Don Bermudo contra sus convecinos Juan Díez Escobar, amanuense de su padre Francisco Díez Bodero, escribano del número, Luis Alonso de la Fuente, jornalero, Francisco Sevilla Bodero, labrador, y Miguel Rodríguez Beña, también labrador, por haber hurtado 12 cuartos de trigo de una panera propiedad de Apolonio Matías Herrán, y contra Manuel Ibáñez Torres, su mujer Águeda Losa Arenillas, quincallera, y Manuela de la Fuente Rodríguez, también vecinos de dicho lugar, por encubrimiento y complicidad en el hurto»

### p136. ARCHV, Sala de Hijosdalgo, caja 1146,16

catálogo. First written down in `vaqueiros-gozon-01/report.md`.

«Pleito de Pedro Álvarez, vecino de Saliencia, concejo de Somiedo (Asturias) y residente en el de Gozón (Asturias).»

### p137. ARCHV, Salas de lo Criminal, cajas 293,4 y 294,1

catálogo. First written down in `quincalleros-pares-23/report.md`.

«El escribano del pleito es Tomás Buchán Pulgar. El expediente se inicia cuando el Gobernador del Crimen comisiona a Lorenzo Martínez del Pozo, receptor de la Chancillería, mediante una real provisión secreta del 29 de noviembre de 1780, para que investigue el robo con violencia ocurrido en la noche del 5 al 6 de noviembre en Matanza de Soria, donde un grupo de personas armadas rompieron la puerta de la iglesia y de la casa del cura y se llevaron todo el dinero, los objetos de plaza [so written], los alimentos y las armas que allí encontraron. En un primer momento, a la investigación se añaden también los hechos ocurridos el 10 de noviembre cuando entraron en casa de Juan Antonio Pérez, cura en Noviercas, llevándose todo el dinero y provocando la muerte de su sobrina Magdalena Ruiz, pero finalmente este crimen queda separado de la investigación por orden directa del Consejo de Castilla para que fuera investigado por el Corregidor de Soria. También se incluirá entre los delitos cometidos por esta cuadrilla el intento de robo en casa de Manuel Arranz, alias “Tobilla”, vecino de Sequera, en Fresno de Cantespino, en la noche del 3 de diciembre de 1780. Tras las investigaciones de Martínez del Pozo, finalmente se acusa a los siguientes personas: - Félix Velázquez, soltero natural de Osma y guarda de los montes de Valdecastilla. - Agustín Llorente, alias “El Lono”, natural del Soto de San Esteban de Gormaz, guarda en Aldealuenga y residente en Piquera. - José López, vecino de San Esteban de Gormaz. - Francisco Olalla, jornalero y vecino del Burgo de Osma. - Juan de Elvira, peón y vecino del Burgo de Osma. - Esteban Casarejos, natural de San Leonardo, quincallero y criado al servicio de Juan de Villanueva en Madrid. - Paulino del Campo, cerrajero, natural de Peroniel y vecino del Burgo de Osma. Además de a los procesados, se investigaron a otras personas como al buhonero Pablo de Olalla, mancebo de sastrería, natural de Cilleruelo y residente en Castiltierra, a Ramón de Olalla, natural de Valvieja y vecino de Castiltierra, o a Francisco Tomé, jornalero y vecino de Grajera. La causa de oficio contra los acusados se inicia el 7 de mayo de 1781, dictándose sentencia de vista el 6 de julio de 1782, por la cual quedan absueltos Francisco de Olalla, Paulino del Campo y Félix Velázquez. A Agustín Llorente, José López y Juan de Elvira se los condena al pago de costas y a Esteban Casarejos se le condena a 6 años en África. Esta sentencia inicial será apelada por el fiscal del crimen, tras la cual se dicta sentencia de revista el 8 de abril de 1783, por la que se anulan las absoluciones previas, salvo las de Paulino del Campo y Félix Velázquez, y se amplían las condenas a todos los procesados, Las diligencias continúan hasta el año 1788 por la venta de bienes para el abono de las costas»

### p138. Archivo Municipal de Puerto Real (AMPR), Secretaría General, Estadística, padrones y censos, Padrón de gitanos, leg. 221-2, padrón de 13 de abril de 1785

transcripción, p. 105. First written down in `gitanos-puerto-real-1783-1785-01/report.md`.

«Diego de Vargas, natural de Rota, herrero de cincuenta y cinco años, su mujer Sebastiana Moreno, de Jerez de la Frontera // de cincuenta años.»

### p139. Archivo Municipal de Puerto Real (AMPR), Secretaría General, Estadística, padrones y censos, Padrón de gitanos, leg. 221-2, padrón de 17 de noviembre de 1783

transcripción, p. 102. First written down in `gitanos-puerto-real-1783-1785-01/report.md`.

«Juan Ramón Filigrana, natural de la ciudad de Sevilla y María Agustina de la Cruz Carrasca de la del Puerto de Santa María, de ejercicio herrero, con Juan Antonio Filigrana, su hijo del propio oficio, de edad de diez y siete años y natural de la dicha ciudad del Puerto.»

### p140. Archivo Municipal de Puerto Real (AMPR), Secretaría General, Estadística, padrones y censos, Padrón de vecinos año 1783, leg. 122-4

según el estudio, p. 82. First written down in `gitanos-puerto-real-1783-1785-01/report.md`.

«la gitana María Niño, hija del anterior»

### p141. Archivo de la Santa Caridad y Misericordia de Arahal, Leg. 17

n224. First written down in `medicina-hospitales/refutacion/arahal.md`.

«n.º 6. Juan Antonio Berreguero, hedad 76 años de estado viudo hijo de otro y de Fran(cis)ca Lopez, natural de Osuna obispado de Sevilla: Entro enfermo pagando por el D.ª Micaela de Torres cinco r(eale)s cada dia; en 12 de Octubre de 1825»

### p142. BNE, 2/31995

p. 239. First written down in `vaqueiros-acevedo-04/report.md`.

«APÉNDICE IV. D. MANUEL ANTONIO CABALLERO FLÓREZ Y VALDÉS, Regidor de Tineo. Principio de las Y por esta razón habiendo muchos Brañas o atempas. términos de estos en partes montañosas y frías, que no se pueden poblar ni habitar continuamente por razón de lo tempestuoso y destemplado, ni dar pan ni otro fruto que pasto, en los meses de verano y estío (porque en los otros están cubiertos de nieve) han arbitrado los dueños el aprovechamiento de llevar pobladores y habitadores en dicho tiempo de verano (que por esto acaso se llaman á estas poblaciones veranias) y por otra razón que luego diré se llamarían á los pobladores vaqueros. Y es que aunque Braña propiamente se dijo del verbo Vacilaría á vocis nomine sumptum, quod significai certain terrae portionein in forestta. M íncheos , v .º Vacaría. Y cualquier sitio fértil de pasto se puede llamar Braña, como hoy los vemos en Asturias tierras riberadas: el lugar y feligresía de Brañas, junto á Oviedo=parroquia de Sta. M. de Brañas contigua y propia de dicha casa y torre de Llamas de Sierra=Z>rawamiera, en Nava =Brañalonga en Tineo (ya que la hermita de Cediella, panteon mortuorio de los Reyes D. Bermudo y su muger, que se mudaron á»

### p143. BNE, 2/31995

p. 111. First written down in `vaqueiros-acevedo-04/report.md`.

«Alguna vez los vaqueiros promovieron graves disturbios, porque se les negaba la honra de llevar las andas de la Virgen, en las procesiones, la cruz ó el estandarte; y, á mordiscos y á palos, sostenían su derecho contra los aldeanos, dentro de la misma iglesia, con escándalo general y olvidados, todos, del lugar sagrado en que se sostenían esas verdaderas batallas campales. Nunca los vaqueiros pudieron saborear el triunfo, porque, siendo los menos, salían vencidos en esas porfiadas luchas, y el párroco tenía que dirimir la contienda contra ellos, porque la mayoría de los aldeanos era inmensa, y la fuerza de la razón tenía que ceder á la razón de la fuerza. Jovellanos sostiene que los vaqueiros despreciaban esas vanas distinciones, hijos del orgullo, por un movimiento de su sencilla generosidad; y nosotros, con irrecusables pruebas á la vista, afirmamos que no podían contarse las causas y pleitos que se originaron de esa división. En 1776 sostuvieron uno muy ruidoso D. Domingo Antonio Suárez y otros vecinos por el estado noble de la parroquia de la Espina, concejo de Salas, contra Pedro Rubio Cuatrines y otros vecinos del estado general, sobre preferencia de asiento y otros honores de iglesia. Pedían los primeros que se les amparase y mantuviese en la posesión y costumbre inmemorial de tomar asiento para oir misa y asistir á las demás funciones de parroquialidad en la capilla mayor, con preferencia á los otros vecinos del estado general y vaqueros, conteniendo á estos en la observancia de sentarse del arco toral atrás. Y los segundos pedían que se les mantuviera en la posesión de oir misa y asistir á los divinos oficios dentro de la capilla mayor y enterrarse en ella promiscuamente con los hidalgos. Se acreditó en este pleito que los nobles te-»

### p144. BNE, 2/31995

p. 89. First written down in `vaqueiros-acevedo-04/report.md`.

«En el de 1759, fòlio 53: Arnizo . —“Domingo Gancedo, hijo lexmo. de Domingo Gancedo. Baquero hijodalgo: hállase ausente en la villa de Madrid. Artosa . — “Santiago deel Gayo, hijo lexmo. de Pedro deel Gayo, Baquero hijodalgo. Busmente . — “Alonso Ganzedo, baquero hijo dalgo. Padrón de 1704: Busmente . — “Alonso Gancedo yjo dalgo. “Thomas Gancedo yjo dalgo. En el de 1794, se encuentra: Lartosa . — “Francisco Gayo, hijo lexmo. de Santiago Gayo, hijodalgo. A los folios 41 y 53: Busmente . — “D. Francisco Parrdo. Sagto. del Regimto. Provincial de Milicias con honores de Thente. Capitn. del mismo Regimto. hombre-bueno. “Bicente Gancedo, hijo legítimo dePedro Gancedo que vino de Siñeriz, hijodalgo. Censo de 1801, fólios 93 y 93 vuelto: “Anto. 0 del Gaio, hijo legitimo de Franco. Gaio, hijo dalgo. Pedro su hijo legítimo y otros que se ignoran sus nombres lo mismo. El Pedro está casado y tiene por su hijo á Luis de la misma calidad. Busmargalí . — “Felipe Frz. ydalgo de privilegio por el concedido abelico auriolis (sic) y por la persona de María Antonia Gonzalez. Fòlio 7 vuelto: Bidural .- “Juan Fernandez Balledor, hijo lejítimo de otro Juan Frz. Balledor y nieto de Domingo Frz. Balledor hijodalgo notorio.»

### p145. BNE, 2/31995

p. 73. First written down in `vaqueiros-acevedo-04/report.md`.

«de las ventajas en todas, bien así como aquellos otros que motivaron la Ley V, Tit. II del Orde namiento de Alcalá, que trata de los que van á otros logares dotra jurediáón por non compir de derecho en el so logar. Sea de ello lo que quiera, afirmamos, contra lo que dijo el Sr. Fuertes de Sierra y contra lo que pudiera pensarse del pleito inserto en la Carta de Jovellanos, que los vaqueiros de alzada lian sido siempre considerados como vecinos de la braña, según consta en cien padrones y en cien archivos diferentes. En 1198 había Garridos, vecinos de Oviedo; á mediados del siglo XIV había vaqueiros de alzada en Carcedo (Belmonte) vecinos de él, y sin ale jarnos del concejo de Navia, donde el Sr. Fuertes Sierra escribía, nos encontramos con el siguiente: “Poder de la villa de Navia. — Sepan quantos esta carta de Poder, e Procuración vieren como primero dia del mes de Mayo de mil y quinientos años, estando Juntos á concejo, á campana Tañida, á la puerta de la villa de Navia, debaxo de un Fresno, según que lo han de uso y oostumbre los vecinos y Moradores de la dicha villa y concejo de Navia, y la mayor parte de ellos especiai estando presentes Alonso Lopez de Aguiar y Alvaro Gonzalez de Navia ..... é Fernando de Parrondo é Andrés Bardazco , vecinos de la feligresia de Piñera etc. Véase como en el pleito sostenido por los vecinos de la villa y concejo de Navia contra el Con de de Bibadeo, fueron parte dos vaqueiros do alzada que eran vecinos de la feligresía de Piñera, sin contar con Fernando Mayo é Juan de la Braña, vecinos déla feligresía de Villayón, y vaqueiros también , en nuestro sentir, que asimismo concurrieron á otorgar el poder aludido. En 7 de Junio de 1 551 se otorgó otra carta de»

### p146. BNE, 2/31995

p. 106, nota 1. First written down in `vaqueiros-acevedo-04/report.md`.

«los párrocos olvidaron el inciso de vaquero ó vaqueiro, para mayor claridad acaso; pero claridad que envolvía la expresión pública de esa nota in famante. (1) Los vaqueiros, sin embargo, contribuían á la erección de los templos; al esplendor de las fiestas de los santos y al sostenimiento del culto religioso. A pesar de esto, en el templo se les reser vaba un lugar de vergüenza, el sacerdote le con juró siempre á que no tocase las cosas de la iglesia y usaba vestiduras y efectos desechados para el servicio religioso de la braña. ¿Qué pasaría en la conciencia del vaqueiro cristiano cuando oyera al sacerdote decir que “delante de Dios y de su justicia no hay categorías ni reyes, ni pontífices, ni guerreros, ni cas idas, ni privilegios, sinó hombres? Recordaría seguramente que Cristo mandó no vengar los agravios, perdonar y amar á los enemigos y á los que nos aborrecen, rezar por nuestros calumniado res y esperar en el cielo la recompensa que Dios prometió á los que lloran, á los oprimidos y á los que sufren en la tierra hambre y sed de justicia. Y no se daba nunca tregua al desprecio; ni un solo día pasaba sin que se recordase al vaqueiro su triste condición. Parecía perpetua, parecía inextinguible la ojeriza que los dividía, á pesar de la humildad, de la pobreza y de la tolerancia de los vaqueiros. (i) Una sola excepción conocemos: la partida de sepelio que se halla al fòlio 114, del libro 2.® de la parroquia de la Espina (Salas); y dice así: “En este año del Señor de mil setectos. setenta y siete á veinte y dos de Enero, yo el infrascripto cura propio de Sn. Vicente de la Espina di sepultura eclesiástica delante del altar de N. a S. a al cadaver de Francisco Fernz. noble, porque habiéndose abierto tres sepulturas en la cappilla maior se hallaron ocupadas: fue marido de Ana Frz. difunta; hizo mem. a de testando, recivió los Stos. Sacramtos. de Penit. Eucharistia y extremaunzn.; y para que assi conste (siendo como fue vez. del lugar de Ablanedo) lo firmo en la Espina dicho dia mes y año. — Manuel Rodrigz. Armesto.»

### p147. BNE, 2/31995

p. 105, nota 1. First written down in `vaqueiros-acevedo-04/report.md`.

«mandato: “D e aquí no pasan ios vaqueiros , como en Soto y en S an Martin de buina (Gudülero), y a,j en fin, teniéndolos en perpetuo entredicho y pri vándolos en absoluto de entrar en la iglesia, gomo en Santiago do JSIovellana, del citado concejo de Üiuliiiero. En la parroquia de Naraval ocurría que si las vaqueiras transpasaban la viga que servía de va lla, en lo que siempre lian puesto gran empeño, y se mezclaban con las aldeanas, éstas solían cortar les la ropa con navaja ó tijeras, y, lo que era más frecuente, unirlas cosiéndoles las sayas. Los vaaueiros no podían subir á las tribunas. ni acercarse al presbiterio, ni llevar en las procesiones cruz, pendón, ó estandarte, ni siquiera tocar los palos de las andas en que iban las imágenes: todo les estaba prohibirlo. Y ^sta división se extendía más allá de la muerto, pues el cadáver del aldeano pobre era conducîd cTâi cementerio en caja con aldabas, y el del vaq neiro, en parihuelas 6 en andas miserables; la cruz de plata O de bronco presidia las exequias de xaldos y marnuetos, v en las de los vaaueiros se usaba una cruz tosca de madera, una cruz mala, com o ellos decían; hasta los can tos funerales y el ta ñido de l as campanas era diferente en los entierros dedos vaqueiros; v en el cementerio , después de las sepulturas ile primera, segunda y tercera clase, e sta última destinada á los pobres de solemnidad, seguían las de los vaqueiros, aparta da^ para < no se aumentara la triste soledad en la pobre tumba del vencido. En las partidas sacramentales (I) casi nunca (1) Partida de bautismo de la parroquia de Villapedre (Navia). “Él domingo 27 de Mayo de dicho año (1629) bapticé yo el dicho cura un niño que se llama Pedro, hijo de D.º el Bueno del Bidural y de su muger. Fueron compadres Jun. Gavilán y Estébana muger de P.°Garrido, vaqueros: advirtioseles el parentesco espiritual y lo firmo de mi nombre ut supra. — Suero Al.º de Trelles,»

### p148. BNE, 2/31995

p. 74. First written down in `vaqueiros-acevedo-04/report.md`.

«poder por los vecinos del concejo de Navia ante el Escribano García Moran, “fecha y otorgada en par de la Iglesia de Santa María de la Elegía de Anleo, á cuyo otorgamiento concurrieron Diego Polar é Diego Polaez, vaqueiros de alzada, y vecinos de la braña de Busmargariz, y advertiremos de paso que si es cierta la aversión que los vaqueiros de alzada tienen al nombre de Diego, como hemos indicado en la página 27, debió nacer después de 1551, puesto que en ese año había vaqueiros que llevaban ese nombre.»

### p149. BUS, ms. A 331/241

no page. First written down in `refutacion/relecturas-ciegas/conversos-moriscos/lectorK.md`.

«En este cabildo entro Juan Perez Bermudez, escrivano de su mag[esta]d, a dar peticion sobre que pide le rreciban por hermano deste ospital, y la dio y se leyo, y el padre mayor apercivio a todos los hermanos arriba nonbrados que para el primero cabildo general bengan ynformados para botar sobre la recepcion del dicho Juan Perez.»

### p150. Boletín de la Real Academia de la Historia, 11 (1887), ed. Fita, núms. 1-65: proceso de Yucé Franco

págs. 8-15. First written down in `la-guardia-proceso-1490-1491-01/report.md`.

«1. — Ávila, viernes 17 de Diciembre, 1490. Demanda contra Jucé Franco entablada por el fiscal D. Alonso de Guevara. . En la noble cibdad de ávila, viernes , dies é siete dias del mes de desienbre, año del nascimiento del nuestro Salvador ihesu christo de mil é quatrocientos é noventa años, estando en los palacios de la abdiencia (1) de la santa Inquisición, á laabdiencia de las vísperas, ante los Reverendos Señores, el doctor don pedro de villada abad de san marciel (2) é de san millán en las iglesias de león é de burgos, é el licenciado Juan lopes de cigales canónigo en la iglesia de cuenca, é frey ferrando de santo domingo de la horden de los predicadores, Inquisidores de la herética pravidad en la dicha cibdad é obispado de ávila, otrosí Jueces Inqui(1) Audiencia. (2) Abad de San Marcelo dignidad de la Catedral de León. [p. 9] sidores especialmente dados é deputados en la causa é negocio, de que de yuso se fará mención por el muy Reverendo Señor é devoto padre el señor prior de santa crus, confesor mayor del Rey é Reyna nuestros Señores ó de su consejo, Inquisidor general en los Reynos de Castilla é Aragón por la abtoridad apostólica (1) en presencia de mí martín peres notario del oñcio de la santa Inquisición de la dicha cibdad é obispado, é de los testigos de yuso escriptos, vi en commo paresció presente el honrrado bachiller alonso de guevara promuttor (2) fiscal de la dicha Inquisición; é dixo á sus Reverencias que por quanto el dicho Reverendo Señor prior de santa crus, avida Relación é información, avía mandado prender á yucé franco judío vezino de tenbleque, é traídolo á la cárcel de la dicha Inquisición desta dicha cibdad de ávila, donde agora estava preso, é así traído, cometiera é cometió la conición (3) de su causa á sus paternidades por una su carta de comisión (4); de la qual dixo que fazía é fizo presentación; Su thenor de la qual es este que se sigue. “Nos Frey tomás de torquemada, prior del monesterio desanta crus de segovia de la horden de los predicadores, confesor del Rey é de la Reyna nuestros Señores é del su consejo, Inquisidor general de la herética apostasía [é] pravidad de los Reynos de castilla é aragón é en todos los otros Reynos tierras é señoríos de sus altezas dado é deputado por la santa sede apostólica, facemos saber á vos, los Reverendos é devotos padres, don pedro de villada doctor en decretos abad de san millán é de san marciel en las iglesias de burgos é león, é Juan lopes de cigales licenciado en santa theología canónigo de cuenca, é á vos frey ferrando de santo do(1) Inocencio VIII, en bula del 4 de Febrero de 1486; donde es de notar esta cláusula: “Tibi alias ecclesiasticas personas idóneas litteratas et Deum tímenles, dummodo sint in Tbeologia magistri, seu in altero jurium doctores seu licentiati, seu ecclesiarum cathedralium canonici, seu alias in dignitate ecclesiastica constituti, toties quoties opus esse cognoveris, assumendi, subrogandi et assumptos amovendi, ac alios similiter qualificatos eorum loco subrogandi , qui pari jurisdictione et facúltate et auctoritate, quibus tu fungeris una cum Ordimriis loconm procedendo, fungatur, plenam liberam et omnimodam concedimus facúltateme (2) Promotor. (3) Conocimiento. (4) Ávila, 27 Agosto 1490. fol. 1 V. [p. 10] mingo presentado en santa theología de la horden de los predicadores, Inquisidores de la herética apostasía [é | pravidad en la dicha cibdad é “obispado de ávila, que nos, por cierta é legítima información que ovimos, mandamos prender las presonas (1) é cuerpos de alonso franco, é lope franco, é garcía franco, é de juan franco, vezinos de la guardia del arzobispado de toledo, é de yucé franco foi. 2 r. judío vezino de tenbleque, é de mosé abenamías judío abitante en la cibdad de camora, é de juan de ocaña é benito garcía, vezinos del dicho lugar de la guardia, é secrestar (2) todos sus bienes por aver hereticado é apostatado, é aver cometido algunas cosas, crimines é delictos contra nuestra santa fe católica, é los mandamos llevar á tener presos en la cárcel de la santa Inquisición de la cibdad de segovia, fasta que de sus causas se conosciesen é fuesen determinados por nos, ó por la presona ó presonas á quienes las cometiésemos, é dellas deviesen conoscer;»

### p151. Boletín de la Real Academia de la Historia, 11 (1887), ed. Fita, núms. 1-65: proceso de Yucé Franco

págs. 32-38. First written down in `la-guardia-proceso-1490-1491-01/report.md`.

«12. — Ávila, jueves, 9 junio 1491. En ávila, jueves, nueve días del mes de junio de xc é uno años. Ante los dichos Reverendos Señores inquisidores el doctor de villada é el licenciado de cigales, yucé franco judío é preso en la cárcel de la dicha inquisición, so cargo del juramento por él fecho dixo que non se acuerda si ha dicho lo que agora dirá, conviene á saber. Dice é confiesa que estando un día mal en tenbleque, podría aver quatro anuos poco más ó ménos, é queriéndolo sangrar maestre yuca tazarte judío, defunto, físico, vesino de tenbleque, en aquel tienpo que le oyera decir é desía á mosé franco hermano deste testigo, judío, defunto, que el dicho maestre yucá é los francos vesinos de la guardia avían fecho con un coracon de un niño christiano é con una hostia consagrada commo los inquisidores non podiesen facer nin proceder en cosa alguna fol. 11 V (1) Cuatro anos antes. (2) Véanse los mapas topográficos de Ocaña (número 631) y de Lillo (número 659), publicados por el Instituto geográfico y estadístico. [p. 32] contra los susodichos francos; é si contra ellos procediesen, que moriesen los inquisidores. Repreguntado que quién (1) eran los dichos francos, que avían entendido en lo susodicho, segund lo que este testigo oyó desir al dicho maestre yucá tazarte judío disiéndolo al dicho su hermano deste testigo, dise quél entendió que lo desían por alonso franco, é johán franco, é garcía franco, é lope franco, vesinos de la guardia; porque en aquella tierra dise que non [a] otros christíanos que se llamen los francos. Repreguntado si oyó este testigo estonces dónde oviesen tomado la dicha hostia é quando oviesen muerto el christiano para sacar el coracon, dixo que no les oyó más desir ni sabe más; é que acabado que lo sangraron, se fueron dende. En la dicha cibdad de ávila, este dicho día, antel dicho Reverendo Señor doctor de villada inquisidor, se retificó en todo lo susodicho el dicho yucé franco judío , estando presentes por per1 fot. 12 r. sonas Religiosas é honestas el devoto padre fray gil Religioso de sancto thomás é iohán blazques capellán de la dicha inquisición.»

### p152. Boletín de la Real Academia de la Historia, 11 (1887), ed. Fita, núms. 1-65: proceso de Yucé Franco

págs. 100-109. First written down in `la-guardia-proceso-1490-1491-01/report.md`.

«23. — Ávila, viernes 30 Setiembre 1491. En la dicha cibdad de ávila, viernes, treynta días del dicho foi. 21 r. mes de setienbre del dicho año del señor del mil é quatrocientos en el proceso de _ „ , , , .. Johán de ocaña. o noventa e uno anos, estando en la. cárcel de la dicha inquisición johán de ocaña, testigo jurado, estando puesto en el tor& [p. 54] mentó dixo é confesó entre otras cosas coramo él é el dicho yuca franco judío con otros christianos é judíos crucificaron un niña christiano en las cuevas de carre ocaña á man derecha; é que la crucificaron en dos palos; é estando así crucificado en los dichos palos lo acotaron con unas sogas; é que le sacaron el coracón, é le posieron unas espinas en las espaldas; é que cogían la sangre del dicho niño en un caldero; é que era de noche quando crucificaron al dicho niño; é tenían lunbre ascendido (1) en la dicha cueva; é que lo quitaron de la dicha crus al dicho niño, é lo levaron á enterrar á cierto logar cabe Santa maría de pera. Lo qual todo dixo este testigo que le desían los que ende estavan presentes que fasían por faser la remenbranca en vituperio de ihesu christo é de su fee.»

### p153. Boletín de la Real Academia de la Historia, 11 (1887), ed. Fita, núms. 1-65: proceso de Yucé Franco

págs. 8-15. First written down in `la-guardia-proceso-1490-1491-01/report.md`.

«31. — Segovia, (martes) 26 Octubre 1490. En la cibdad de Segovia á veynte é seys días de otubre (5) de xc años. El maestro fray alonso enrriques, testigo jurado, dixo que esentiendan aprovechar. Testigos que fueron presentes antón goncales é juan de león notarios.” Al margen: “non enpesca; que fue yerro, é está en otra parte.” (1) (muchacho). (2) Sic. — El oyente pudo mal comprender, y confundir acaso (once) con intf (dos). (3) 127 iniN (ese hombre).— La misma expresión se transluce en la verídica narración que hizo San Lucas (Evang. xxiii, 4; Act. v, 28). (4) Inquisidores. (5) No se opone esta fecha á la carta de comisión, que despachó el inquisidor general Fray Tomás de Torquemada (27 Agosto 1490) mandando á los inquisidores de Segovia que se inhibiesen del proceso que encomendó á los de Avila. Estos pudieron hacerse cargo de la declaración presente en Segovia. [p. 58] tando con un judío que estava preso en la cárcel, yendo este testigo en hábito de judío por mandado de sus Reverencias fablando con él en ebrayco y romance , preguntándole este testigo al foi.22v. dicho judío que porqué le avían traído allí preso, así á él commo á los otros que traxieron de la guardia, le dixo medio ebrayco é medio romance que por la muerte de un mochacho , nabar , que dieron por oddohays\ este qual nonbre llaman los judíos por vituperio á nuestro Redemptor ihesu christo, rogando el judío á este testigo afetuosamente que non lo dixiese sinón á don Abrahén, é que fuese muy secreto por amor del criador. Esto oyó aquel día Antonio de ávila, segund agorase le acuerda á este testigo; é dende en ocho ó dies dias , poco mas ó menos, se vistió este testigo de la mesma manera, é por mandado del Reverendo padre fray fernando (1) tornó á fablar con él. Al qual non falló commo el día primero, mostrando tener gran miedo del dicho Antonio de ávila, que non barruntase algo. E que deste caso non sabe más.»

### p154. Boletín de la Real Academia de la Historia, 11 (1887), ed. Fita, núms. 1-65: proceso de Yucé Franco

págs. 46-50. First written down in `la-guardia-proceso-1490-1491-01/report.md`.

«37. — Ávila, sábado, 8 Octubre 1491. En ei proceso En la dicha cibdad de ávila, sábado, ocho días de otubre de de benito g-arcía „ _ mcccc xei anos. Paresció el dicho benito garcía en la abdiencia ante sus Revecontra yucé rendas; el qual, mediante juramento que fiso, dixo que estando dLuxo ° a ^ benito preso en la cárcel de la dicha inquisición ayunó dos días del Jar.cia a iudai" ayuno de la Reyna ester (1), porque yucé franco, questá preso en la dicha cárcel, le dixo del dicho ayuno porque el mismo judiólo ayunava á la sazón; é dixo este dicho testigo que estando en la dicha cárcel preso, quel dicho yucé franco le inpuso, é dixo que cómmo podía ser que oviese dios parido (2), dando á entender á este testigo que non era posible; é ese testigo confesante por entonces dise que así lo creyó.»

### p155. Boletín de la Real Academia de la Historia, 11 (1887), ed. Fita, núms. 1-65: proceso de Yucé Franco

págs. 69-70. First written down in `la-guardia-proceso-1490-1491-01/report.md`.

«45. — Salamanca, martes, 25 Octubre 1491. En la muy noble cibdad de Salamanca, martes, veynte é cinco foi. 27 r. días del mes de otabre, año del nascimiento del nuestro Salvador ihesu'christo de mil é quatrocientos é noventa é uno años, estando en el monesterio de Santistevan de la dicha cibdad el Re- los votos de los Señores 1 c ^ verendo padre fray fernando de Santo domingo inquisidor de la trados. cibdad é obispado de avila, para ver ó determinar este dicho proceso, fiso convocar é llamar á los Señores de yuso escriptos; conviene á saber: Al maestro fray iohán de sanclispiritus , catedrático de la cátreda (1) de ebrayco; é al maestro fray diego de bretonia catredático de la cátreda de brivia (2); é á fray antonio de la peña presentado en santa theología, prior del dicho monesterio de Santistevan; é al Señor doctor antón Rodrigues cornejo, catredático de Sesto é clementinas; é al Señor doctor diego de burgos catredático de decreto; é al Señor doctor iohán de covillas catredático de cánones en la universidad é estudio de la dicha cibdad de Salamanca; é á fray Sebastián de hpete Religioso del dicho monesterio de Santistevan. Los quales dichos letrados venieron todos é se juntaron con su Reverencia en el dicho monesterio; é estando así juntos, luego su Reverencia tomó é rescibió juramento de los dichos letrados é de cada uno dellos, en forma devida de derecho, sobre la señal de la crus é sobre los santos evangelios, en que cada uno de los susodichos puso su mano derecha, que guardarían secreto de todas las cosas que con ellos fuesen consultadas, tocantes al santo oficio de la inquisición, especialmente de las cosas contenidas en este dicho proceso, é que non lo revelarían á persona alguna fasta (1) Sic. (2) Biblia, ó Sagrada Escritura. [p. 70] fot. 27 v. que fuese sentenciado é determinado, é que segund dios é sus conciencias .é derecho canónico determinarían é derían verdad é votarían en este dicho proceso é cabsa, é qué sentencia se devía dar en este dicho proceso, é que non dirían nin descubrirían los votos que cada uno dava nin otra cosa alguna de las que pertenescen guardar secreto; señaladamente los nonbres de los testigos que dexieron é deposieron en esta dicha cabsa, non los dirían nin descubrirían en ningund tienpo. Los quales dichos Señores letrados, así los théologos commo los canonistas, fesieron el dicho juramento, en forma de derecho, de guardar secreto; el qual fesieron en presencia de mí, iohán de león notario de la dicha inquisición. Testigos que fueron presentes el Señor licenciado iohán lopes de palacios ruvios é iohán peres capellán del colegio de sant bartholomé de la dicha cibdad de Salamanca.»

### p156. Boletín de la Real Academia de la Historia, 11 (1887), ed. Fita, núms. 1-65: proceso de Yucé Franco

págs. 15-21. First written down in `la-guardia-proceso-1490-1491-01/report.md`.

«46.— Salamanca, viernes, 28 Octubre 1491. É después desto, en la dicha cibdad de Salamanca, viernes,, veynte é ocho días del dicho mes de otubre del dicho año del Señor de mil é quatrocientos é noventa é uno años, estando en el dicho monesterio de Santistevan de la dicha cibdad é en presencia de mí el dicho iohán de león notario, el dicho Reverendo padre fray fernando de Santo domingo inquisidor é los dichos Señores letrados, conviene á saber, el maestro fray johán sanctispiritus , é el maestro fray diego de bretonia, é el presentado fray antonio de la peña, é fray Sebastián dehuete Religioso del dicho monesterio, theólogos, é los Señores doctores antón rodrigues cornejo, é diego de burgos, é iohán de covillas, canonistas é catredáticos del dicho estudio de Salamanca, vieron este dicho proceso del dicho yucé franco judío. El qual así visto é examinado por los dichos Señores letrados, así theólogos commo canonistas, todos juntos votando en este proceso é dando en él su parescer dixieron é declararon quel dicho yucé franco judío de ve ser declarado aver cometido el dicho delicto juntamente é sevendo participante con otros christianos, é seyendo fautor é participador del dicho crimen de heregía, é inpididor del santo oficio de la inquisición; é que por tal deve ser declarado, é relaxado á la [p. 71] curia é braco seglar, é sus bienes confiscados á la cámara é fisco de sus altezas. Testigos los sobredichos (1). 5. Publicación de los testigos. Reparos y defensa, tormentos y postrera confesión del reo.»

### p157. Boletín de la Real Academia de la Historia, 11 (1887), ed. Fita, núms. 1-65: proceso de Yucé Franco

págs. 65-67. First written down in `la-guardia-proceso-1490-1491-01/report.md`.

«53. — Ávila, viernes, 4 Noviembre 1491. En la dicha cibdad de avila, viernes, quatro días del mes de novienbre del dicho año del Señor de mil é quatrocientos é noventa é uno años, estando en la cárcel de la dicha inquisición antel dicho Reverendo padre fray fernando de Santo domingo inquisidor é en presencia de mí el dicho iohán de león notario, En ei proceso de iohán de ocaña, que en la dicha cárcel está preso, so- cargo de iuiohán de ocaña. J , ramento que fiso, añadiendo en sus deposiciones dixo que los dichos judíos escomencaron á desir é desían primero todos los foi. 37 r. dichos vituperios que dicho tiene en sus deposiciones. E quando los dichos judíos acabavan de desir los dichos vituperios, mandavan los dichos judíos á este confesante é testigo, é á los otros christianos que dexiesen los dichos vituperios al dicho niño, estando crucificado en persona de ihesu christo. É así este confesante é todos los dichos christianos desían todos los dichos vituperios. Preguntado este dicho confesante é testigo si sabía él las dichas palabras de vituperios, que dicho tiene, si non gelas enseñaran los dichos judíos dixo que non las sabía desir ni supiera si non gelas enseñaran los dichos judíos. Este dicho día, fué reproduto este dicho testigo johán de ocaña por el dicho promotor fiscal para en prueva de su intención antel dicho Reverendo padre fray fernando de Santo domingo inquisidor, estando presentes por personas Religiosas é discretas, para esto deputadas por sus Reverencias, el devoto padre fray johán gallego Religioso de Santo thomás de ávila é iohán blazques ca [p. 91] pellán de la dicha inquisición; é fuéle leído su dicho, ó dixo que se retificava á afirmava en ello, é que era así verdad commo de suso se contiene, so cargo del dicho juramento que fecho avía.»

### p158. Boletín de la Real Academia de la Historia, 11 (1887), ed. Fita, núms. 1-65: proceso de Yucé Franco

págs. 61-62. First written down in `la-guardia-proceso-1490-1491-01/report.md`.

«55. — Ávila, viernes, 4 Noviembre 1491. E después desto, en la dicha cibdad de ávila, viernes, quat.ro días del dicho mes de novienbre del dicho año del Señor de níill é quatrocientos é noventa é uno años, fué reproduto este dicho testigo por el dicho promotor fiscal ante sus Reverencias para en pr ueva de su intención, estando presentes por personas Religiosas é discretas, para esto deputadas, el devoto padre fray juan gallego flayre de Santo thomás de ávila é iohán blazques capellán de la dicha inquisición al dicho don ca franco judío; é fuele leído su dicho al dicho don ca franco judío; é dixo que era así verdad commo de suso se contiene, é que se retificava é afirmaba en ello mediante juramento que fiso segund su ley ante sus Reverencias é ante dichas personas Religiosas é discretas.»

### p159. Boletín de la Real Academia de la Historia, 11 (1887), ed. Fita, núms. 1-65: proceso de Yucé Franco

págs. 8-15. First written down in `la-guardia-proceso-1490-1491-01/report.md`.

«6. — Ávila, viernes 21 Octubre, 1491. Presentación de la provanca del dicho promotor fiscal. E después desto, en la dicha cibdad de ávila, este dicho día viernes veynte ó un días del dicho mes de otubre del dicho año del Señor de mil é quatrocientos é noventa é uno años, estando en las casas de la dicha inquisición, á la dicha abdiencia de la tercia, ante los dichos Reverendos Señores inquisidores estando [p. 27] sentados oyendo é librando los pleytos é cabsas que antellos eran pendientes cerca del dicho delicto, é en presencia de mí el dicho johán de león notario é de los testigos de yuso escriptos, paresció presente el dicho bachiller alonso de guevara promotor fiscal de la dicha ynquisición, é dixo que para en prueba de su intención sobre lo contenido en las dichas sus demandas é adición, que presentava é reproducía é presentó é reproduxo la provanca é testigos de que adelante se fará mención; ó que pedía é pedió á sus Reverencias fuesen examinados los dichos testigos delante las personas discretas é Religiosas segund forma de derecho. E luego los dichos Reverendos Señores inquisidores dixieron que oían lo quel dicho promotor fiscal desía, é que avian é ovieron por presentados los dichos testigos é provanca del dicho promotor fiscal, é estavan prestos de los examinar delante las dichas personas Religiosas para más justificación de su proceso. Testigos, que fueron presentes, el dicho Señor Alguasil nicolás velón, é francisco bezerra carcelero, é antón gonsales notario. (En blanco.) foi.'9.v. Deposiciones é confesiones del dicho yucé franco judío para p fol. 10 r. la provanca de contenido en la primera é segunda demandas, promotor fiscal. que por el fiscal fueron puestas contra el dicho yucé franco.»

### p160. Boletín de la Real Academia de la Historia, 11 (1887), ed. Fita, núms. 1-65: proceso de Yucé Franco

págs. 96-97. First written down in `la-guardia-proceso-1490-1491-01/report.md`.

«E por quanto al presente somos ocupado en otros muchos é arduos negocios, é de las dichas causas, ni de algunos dellas, non podemos por nuestra presona conoscer, confiando de la legalidad sciencia speriencia é sana consciencia de vos, los dichos Reverendos padres Inquisidores, é de qualquier de vos, é que sois tales presonas que bien é fielmente farés (3) lo que por nos vos fuere encomendado, é cerca dello descargaremos nuestra conciencia, por el tenor de la presente cometemos á vos, los dichos Reverendos padres Inquisidores, é á cada uno de vos, por sí in solidum , las dichas causas é procesos de los sobredichos, é de cualquier dellos, é de todas las otras presonas, que con ellos ó cualquier dellos ayan seido partícipes, cónplices ó secaces (4) en los dichos crimines é delictos cometidos en qualquier manera contra nuestra santa fe católica, é de los fautores, consiliatores , defensores, sabidores, encubridores é culpantes en cualquier manera, para que cerca dello podades aver é rescebir qualesquier informaciones de qualesquier partes de todos los dichos Reynos, é tomar é (1) Sic. (2) Secuestrar. (3) Haréis. (4) Secuaces. [p. 11] esaminar qualesquier testigos, é inquirir couoscer proceder encarcelar declarar sentenciar é relaxar al braco seglar los que fallardes (1) culpados, asolver é liberar á los que fueren sin culpa, é faser cerca dello todas las otras cosas, é cada una dellas que nos mesmo faríamos presente siendo; para lo qual todo, que dicho es, é para cada una cosa é parle dello, damos todo nuestro poder conplido, é cometemos nuestras vezes apostólicas á vos, los dichos Reverendos padres Inquisidores , é á cada uno é qualesquier de vos por sí in solidum, doñee eas ad nos duxerimus revocandas, con todas sus incidencias é dependencias, anexidades é conexidades é con poder de citar é llamar é conpeler á los dichos testigos en qualquier parte que estuvieren, é proceder contra ellos é qualquier dellos por la censura eclesiástica é por todos los otros remedios del derecho. E por el thenor de la presente mandamos á los Reverendos padres Inquisidores de la dicha cibdad é obispado de segovia, é á cada uno é qualquier dellos, en cuyo poder están los sobredichos presos, que luego vos los den é entreguen presos en buena guarda é recabdo. En testimonio de lo qual mandamos dar la presente, firmada de nuestro nonbre, é sellada con nuestro sello, é subscrita del notario secretario nuestro, yuso escrito. Dada en el monesterio de santo thomás de la dicha horden de los predicadores , que es fuera é cerca de los muros de la dicha cibdad de ávila , á veynte é siete días del mes de agosto, año del nascimiento de nuestro Salvador ihesu christo de mil é quatrocientos é noventa años. Testigos llamados é rogados, que á esto fueron presentes, el padre frey alonso de valisa Religioso de la dicha horden é el Reverendo doctor tristán de medina canónigo de la iglesia de ávila, é otros — Frater tilomas Prior et lnquisitor generalis. — Tristanus doctor. — Por mandado de su muy Reverenda Paternidad, Antonius de frías appostolicus notarius .” É fecha la dicha presentación de la dicha carta de comisión, suso encorporada, ante sus Reverencias, luego dixo el dicho promuttor fiscal que pedía é pedió, é requería é requerió, en la mejor (1) Hallareis. [p. 12] forma que podía é devía de derecho, á sus paternidades que mandasen traer ála dicha audiencia ante sus reverencias al dicho yucé franco judío, vezino de tenbleque, por quanto él entendía poner cierta demanda é denunciación al dicho yucé franco judío ante sus reverencias sobre el delicto de la heregía; é que si lo asi fiziesen, que harían bien; donde no, protestó de se quexar, etc. É luego sus reverencias dixieron que lo oían, é que estavan prestos de fazer justicia; é mandaron á niculás vellón su alguasil, que presente estava, que traxese é presentase ante sus Reverenciasen la dicha abdiencia al dicho judío. É el dicho alguasil fué por él, é traxo é presentó en la dicha abdiencia ante sus Reverencias al dicho yucé francó. E luego el dicho promuttor fiscal presentó é leer fizo por mí el dicho notario ante sus paternidades un escrito de demanda é denunciación, fecho en papel; su thenor del qual es este que se sigue. foi. 8r. “Muy Reverendos é virtuosos señores. Yo, el bachiller alonso Demanda del , , ’ _ . . .»

### p161. Boletín de la Real Academia de la Historia, 11 (1887), ed. Fita, núms. 1-65: proceso de Yucé Franco

págs. 96-97. First written down in `la-guardia-proceso-1490-1491-01/report.md`.

«Testigos que fueron presentes, el Señor corregidor álvaro de Santistevan é iohán de león notario de la dicha inquisición. Provanca que sobrevino contra el dicho yucé franco judío después de lo susodicho. Este dicho día luego incontinente, yo el dicho antón goncales notario vi commo públicamente el dicho benito garcía, que fue uno de los que fueron relaxados, dixo é confesó ser verdad el dicho delicto de que avía seydo acusado, y que todo era verdad commo en sus confesiones se contenía é contiene, é que se afirmava é' afirmó en ello, é pedía é pidió á dios nuestro Señor misericordia de sus pecados. Á lo qual fueron presentes el dicho Señnr corregidor é iohán de león notario de la dicha inquisición. Este dicho día, luego incontinente, yo el dicho antón goncales notario vi commo públicamente el dicho iohán de ocaña, que fue uno de los que se relaxaron, estando atado al palo dixo é confesó ser verdad todo lo contenido en la sentencia que contra él fué foi. 45 v. dada, y que todo era verdad commo en sus confesiones se contenía, é que se afirmava é afirmó en ello, é pedía é pedió á dios nuestro Señor misericordia. Testigos que fueron presentes, el dicho Señor corregidor álvaro de santistevan é iohán de león notario de la dicha inquisición. ' • Este dicho día, luego incontinente, yo el dicho antón goncales notario vi commo públicamente el dicho iohán franco, estando atado al palo donde lo quemaron, dixo é confesó ser verdad todo lo contenido en las confesiones que delante sus Reverencias tenía fechas ; é que se afirmava é se afirmó en ellas rogando á dios oviese misericordia de su ánima. Testigos que fueron presentes, el Señor corregidor álvaro de santistevan ó iohán de león notario de la dicha inquisición. r [p. 109] 8. Probanzas que sobrevinieron por parte del sacristán de la Guardia y de Gabriel Sánchez.»

### p162. Boletín de la Real Academia de la Historia, 11 (1887), ed. Fita, relación de los autos de Toledo, 289-311

págs. 292-294. First written down in `inquisicion-toledo-relacion-01/report.md`.

«2. — Comienzo del relato anónimo. La Inquisición en Toledo durante el afío 1485, á partir del 24 de Mayo. Porque el infinito Redemtor nuestro ihesu christo sea alabado por todas las cosas que él faze, y por el ensalcamiento de su sancta fe católica, sepan todos los suscesores después de nos que en el año de mil y quatro cientos y ochenta y cinco años en el mes de mayo fue emhiada á esta muy noble cibdad de toledo la sancta inquisición contra la herética pravedad por los muy esclarescidos Reyes don Fernando y doña ysabel propietaria de estos Reynos de castilla, y reynantes en los dichos Reynos y en lo& Reynos de aragón y Sicilia en muy grand paz y tranquilidad. De foi. 85 v. la qual dicha inquisición fueron administradores Don Vasco quVsTíoreVen Ramírez de Ribera arcediano de talavera, y pero díaz de la costana licenciado en teología canónigo en la iglesia de burgos; con los quales venía un capellán de la dicha Señora Rey na por promotor fiscal é acusador y denunciador de la heregía; y vino por Justicia alguazily executor Juan de alfaro, un hidalgo natural de la cibdad de Sevilla; y con ellos dos notarios. Y el dicho licenciado predicó el tercero dia de pasqua de espíritu sancto (1) notificando la bulla del papa y los poderes que trayan para la dicha cabsa y puso sentencia de excomunión mayor á qualquiera que fuese contra la dicha inquisición en dicho ó en fecho ó en consejo. E truxeron un libro de evangelios é una cruz, en que todos juraron públicamente desir en servicio de dios y del dicho Rey y en el ensalcamiento de la sancta fe católica, é defender y amparar los administradores de la dicha sancta inquisición, é notifi(1) Martes, 24 de Mayo 1485. [p. 293] cando á todos los que avian judayzado que se volviesen á la sancta fe católica, é viniesen á reconciliación; para lo qual les asignó término de quarenta dias. De lo qual pusieron sus cartas de edicto en las puertas de la iglesia mayor. É pasaron bien quinze dias que no venía ninguno á reconciliación, por quanto los conversos, que en esta cibdad vivían, tenían ordenada una trayción para el dia de Corpus christi (1), quando la gente christiana fuese en processión con el cuerpo de ihesu christo , salir en las quatro calles y matar á los dichos inquisidores é á todos los otros señores é cavalleros, é toda la gente christiana; é tenían ordenado de tomar las puertas é la cibdad é la torre de la iglesia mayor, é se alzar con la dicha cibdad contra el Rey. E plugo á nuestro Redemptor ihesu christo que la víspera del dia de Corpus christi fue sabida é descubierta la dicha trayción ; é gomez manrique, que era corregidor á la sazón en la dicha cibdad por el Rey, prendió á algunos conversos que eran en la trayción, é supo la verdad é lo que tenían ordenado. É otro dia antes que la processión saliese, mandó enforcar un hombre (2) de los dichos que prendió; é después prendieron al bachiller de la torre que era uno de los capitanes, y lo colgaron, é á otros quatro hombres. E porque vido gómez manrique corregidor, que faziendo justicia de tanta gente, la cibdad se despoblaría, acordó de les dar pena de dinero á cada uno commo tenía, para la guerra de los moros. E commo los conversos vieron que ya no tenían otro medio, y por miedo de ser quemados, vino mucha gente de ellos á reconciliación, bien parece más por fuerca que no por voluntad de se volver á la sancta fe católica. E después de cumplido el término de los dichos quarenta (1) 2 Junio.— Compárese la conjuración coetánea que en Zaragoza se terminó con el martirio (15 Setiembre) de San Pedro Arbués. (2) “Que se llamava lope [majurico cal[ce]tero. Los otros se llamaban Miguel de [Sepúlv?]veda jubetero [vezino?] de valencia hilador de sela, Juan [de?] la trinidad, que vivía en las casas que después fueron de Juan ponce, y agora son del arcobispo de toledo don juan martinez siliceo. Este fue ahorcado, vestida una lobita, y en ella una cruz de la trinidad. El otro se llamava juan de valladolid barbero, según yo me informé de algunas personas contiguas que [se hallaron presentes]”.— Nota de Sebastián de Orozco. fol. 86 r [p. 294] dias (1), pusieron cartas de excomunión contra todos los que supiesen quien avía incurrido en algún caso de heregía , [é no] lo viniese atestiguando; paralo cual asignaron término de sesenta dias; y cumplido el dicho término, dieron término de otros treynta dias que fueron noventa dias (2). En este medio término llamaron á los Rabíes de los Judíos , é les tomaron juramento en su ley ,»

### p163. Gaceta de Madrid, 1887/128

343 ó 344. First written down in `origen-quinquis/fichas/g1836.jsonl`.

«Julián Moreno y su mujer Rosa Sanchez, vecinos del arrabal del puente... sin residencia fija, su oficio quinquilleros»

### p164. Gaceta de Madrid, 1887/238

p. 610. First written down in `origen-quinquis/refutacion-moreno.md`.

«Acisclo Moreno Pérez, natural y vecino de Huerta del Rey, provincia de Burgos […] de treinta y dos años de edad, casado, quinquillero; Manuel Moreno Sanz, vecino de Madrid, habitante en la calle de la Paloma, números 26 y 28, de veinticinco años de edad, soltero, quinquillero; Juana Collado Cruz, vecina de Madrid, habitante en la misma casa que el anterior, de diez y siete años de edad, soltera, quinquillera, y María Mas García, vecina de Madrid, habitante en la calle de la Ventosa, núm. 4, de treinta y un años de edad, casada, quinquillera»

### p165. Gaceta de Madrid, 1887/238

610. First written down in `origen-quinquis/fichas/gplural.jsonl`.

«María Mas García, vecina de Madrid, habitante en la calle de la Ventosa»

### p166. Gaceta de Madrid, 1887/248

718 ó 719. First written down in `origen-quinquis/fichas/gplural.jsonl`.

«María García Martínez, vecina de Medina de las Torres, viuda, quincallera y mayor de edad»

### p167. Gaceta de Madrid, 1888/290

p. 167. First written down in `origen-quinquis/refutacion-moreno.md`.

«Bibiano Moreno Sanz, natural de Cuevas de Velasco, provincia de Cuenca, casado, quinquillero»

### p168. Gaceta de Madrid, 1900/072

2. First written down in `origen-quinquis/fichas/g1890.jsonl`.

«casado [sic] con Vicente Esteban, natural de Soto Sancho»

### p169. Gaceta de Madrid, 1901/226

no page. First written down in `origen-quinquis/fichas/g1890.jsonl`.

«Manuel Alocén, quincallero, casado con una tal Pantaleona López Jiménez, domiciliado en Córcoles»

### p170. Gaceta de Madrid, 1902/148

2. First written down in `origen-quinquis/fichas/g1890.jsonl`.

«Miguel Moreno Collado, también quincallero ambulante, vecino que fué de Calatayud... y á su mujer»

### p171. Gaceta de Madrid, 1902/148

pp. 908-909. First written down in `origen-quinquis/refutacion-moreno.md`.

«los muchachos que dijeron llamarse Bibiano Mallén de la Cruz, hijo de Guillermo y Ceferina, y el otro Modesto Pérez Más, hijo de María, y que ignoraba el nombre de su padre […] ambos de once años de edad, quincalleros ambulantes, que en Enero último iban en compañía de Miguel Moreno Collado, también quincallero ambulante, vecino que fué de Calatayud […] nombrado quincallero Miguel Moreno Collado y á su mujer»

### p172. Gaceta de Madrid, 1904/075

p. 1071. First written down in `origen-quinquis/refutacion-moreno.md`.

«Vicente Díaz Berzosa, de cincuenta años, natural de esta villa, viudo; Sotero Moreno Mas, de veintiún años, soltero, natural de Zafrilla; y Ana María Mas y Moreno, de dieciocho años, soltera, natural de Torralba de los Frailes, todos sin domicilio fijo, quincalleros ambulantes»

### p173. Gaceta de Madrid, 1906/184

p. 42. First written down in `origen-quinquis/refutacion-moreno.md`.

«Julián García Mas, soltero, de veintiocho años, natural de Zaragoza.—Bibiano Moreno, alias Collaos, de diez y siete años, soltero, quincallero.—Juan Moreno Mas, de quince años, soltero, natural de Avila»

### p174. Gaceta de Madrid, 1906/255

p. 1033. First written down in `origen-quinquis/refutacion-moreno.md`.

«Bernabea Moreno Ortega, de veintidós años, hija de Rufino y Petra, natural de Cumbaya [sic] (Zaragoza), quinquilleros, sin domicilio»

### p175. Gaceta de Madrid, 1907/118

3. First written down in `origen-quinquis/fichas/gplural.jsonl`.

«de oficio quincallera; y á Remedios Fajardo Gómez»

### p176. Gaceta de Madrid, 1907/345

p. 942. First written down in `origen-quinquis/refutacion-moreno.md`.

«Eusebia Moreno Ortega, natural de Miño, provincia de Soria, de diez y siete años, soltera, hija de Rufino y Petra, quincallera»

### p177. Gaceta de Madrid, 1908/287

no page. First written down in `origen-quinquis/refutacion-virosta.md`.

«Ramón Santa María (expósito) y Pedro Iglesias (expósito)»

### p178. ARCHV, Causas secretas, caja 33,21

imágenes 72-73 (f. 30). First written down in `casas-correccion-26/report.md`.

«No puedo prescindir de este echo tan escandaloso. Los Hospitales son para los Pobres: las reclusas de la Galera lo son notoriamente y de maior atencion que los que por su ociosidad y olgazaneria trastornan el orn de la sociedad, a estas seles admite: no se que razon habra para no hacerlo a aquellas: estar ya en las Puertas del Hospital y hacerlas retroceder creo es contra los principios de la caridad y humanidad»

### p179. ARCHV, Causas secretas, caja 33,21

imagen 97 (f. 41v). First written down in `casas-correccion-26/report.md`.

«hasta en número de cerca de sesenta que contiene la reclusion»
