#!/usr/bin/env python3
"""Looks for records that contradict one another, or that say more than their evidence allows, across the whole published database.
  python3 tools/anomalies.py                 how many there are of each kind
  python3 tools/anomalies.py list <kind>     the cases of one kind, with their identifiers
  python3 tools/anomalies.py about P-…       everything found on one record
An anomaly is not an error. It means: be careful here, and look at the document before relying on this. Two sources may truly disagree, and the
dead were sometimes tried. Nothing is changed in the database by this program.
Claims already marked as corrected, refuted or superseded are left out: they are kept on purpose.
When somebody has looked at a case, the result goes in tools/anomalies_reviewed.json, and the case is counted as looked at, not hidden."""
import sys,os,json,math,datetime
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import limits as LM
from lib import norm
REVIEWED=os.path.join(HERE,'anomalies_reviewed.json')

# A claim that stands, that somebody states and that nobody denies
SAID="k.standing=1 AND COALESCE(k.modality,'')<>'asked' AND COALESCE(k.stance,'')<>'denies'"
YEAR=lambda x:f"CAST(substr({x},1,4) AS INTEGER)"
OF_THE_DOCUMENT="('image','blind_rereading','ocr','htr')"
# Acts that only somebody alive can do. A trial against the memory of a dead person is not among the exceptions here: it is shown, and explained when somebody looks at it
ALIVE="('accused','convicted','defendant','witness','petitioner','complainant','judge','author','signatory','enforcer','clerk')"
IN_LIFE="('was_in','resides_in','vecino_of','occupation','age','marriage','signature','testimony','stays_in')"

# kind: conflict      both things can hardly be true of one person or one event
#       disagreement  the sources, or those who speak in them, say different things. This is often history and not a fault
#       overreach     something stands on less than it seems to
# Each query gives: identifier the case is about, its label, a second identifier or nothing, and the detail
CHECKS=[
 ('act_after_death','conflict','Somebody acts, testifies or is tried after their recorded death','Alguien actúa, declara o es juzgado después de la muerte que consta',
  f"""SELECT p.id,p.label,k.id,k.value||', '||e.date_text||'. Death: '||substr(p.death_to,1,10) FROM persons p JOIN claims k ON k.subject=p.id JOIN events e ON e.id=k.object
      WHERE {SAID} AND k.predicate='takes_part_in' AND k.value IN {ALIVE} AND COALESCE(k.presence,'')<>'not_there' AND e.date_from>p.death_to
      UNION ALL SELECT p.id,p.label,k.id,k.predicate||' '||COALESCE(k.value,'')||', '||COALESCE(k.date_text,k.date_from)||'. Death: '||substr(p.death_to,1,10) FROM persons p JOIN claims k ON k.subject=p.id
      WHERE {SAID} AND k.predicate IN {IN_LIFE} AND COALESCE(k.presence,'')<>'not_there' AND k.date_from>p.death_to"""),
 ('act_before_birth','conflict','Somebody acts before they were born','Alguien actúa antes de nacer',
  f"""SELECT p.id,p.label,k.id,k.value||', '||e.date_text||'. Birth: '||substr(p.birth_from,1,10) FROM persons p JOIN claims k ON k.subject=p.id JOIN events e ON e.id=k.object
      WHERE {SAID} AND k.predicate='takes_part_in' AND k.value<>'mentioned' AND COALESCE(e.date_end_to,e.date_to)<p.birth_from
      UNION ALL SELECT p.id,p.label,k.id,k.predicate||' '||COALESCE(k.value,'')||', '||COALESCE(k.date_text,k.date_to)||'. Birth: '||substr(p.birth_from,1,10) FROM persons p JOIN claims k ON k.subject=p.id
      WHERE {SAID} AND k.predicate IN {IN_LIFE} AND k.date_to<p.birth_from"""),
 ('life_too_long','conflict',f'One person appears over more than {LM.OLDEST-5} years: perhaps two people joined','Una persona aparece a lo largo de más de 95 años: quizá son dos personas unidas',
  f"""SELECT id,label,NULL,a||' to '||b FROM (SELECT p.id,p.label,MIN(k.date_to) a,MAX(k.date_from) b FROM persons p JOIN claims k ON k.subject=p.id
      WHERE {SAID} AND COALESCE(k.presence,'')<>'not_there' AND k.predicate IN ('was_in','resides_in','vecino_of','occupation','age','marriage','signature','testimony','stays_in','birth','baptism','death') GROUP BY p.id)
      WHERE {YEAR('b')}-{YEAR('a')}>{LM.OLDEST-5}"""),
 ('ages_disagree','conflict','The ages given for one person cannot all be right','Las edades que constan de una persona no pueden ser todas ciertas',
  "SELECT id,label,NULL,'born between '||substr(birth_from,1,4)||' and '||substr(birth_to,1,4)||', by ages that do not meet' FROM persons WHERE birth_basis='computed_ages_disagree'"),
 ('parent_out_of_age','conflict','A mother or father who was too young, too old or already dead when the child was born','Una madre o un padre demasiado joven, demasiado mayor o ya muerto cuando nació el hijo',
  f"""SELECT a.id,a.label,k.id,k.predicate||' '||b.label||'. Parent born '||COALESCE(substr(a.birth_from,1,4),'?')||', died '||COALESCE(substr(a.death_to,1,4),'?')||'; child born '||substr(b.birth_from,1,4)||'-'||substr(b.birth_to,1,4)
      FROM claims k JOIN persons a ON a.id=k.subject JOIN persons b ON b.id=k.object WHERE {SAID} AND k.predicate IN ('father_of','mother_of') AND COALESCE(k.tie_kind,'birth')='birth'
      AND ({YEAR('b.birth_to')}-{YEAR('a.birth_from')}<CASE k.predicate WHEN 'mother_of' THEN {LM.AGE_MOTHER} ELSE {LM.AGE_FATHER} END
        OR {YEAR('b.birth_from')}-{YEAR('a.birth_to')}>CASE k.predicate WHEN 'mother_of' THEN {LM.OLDEST_MOTHER} ELSE 80 END OR {YEAR('b.birth_from')}-{YEAR('a.death_to')}>(k.predicate='father_of'))"""),
 ('two_ties_at_once','conflict','Two people are parent and child, and also siblings, a couple, or parent and child the other way round','Dos personas son progenitor e hijo y, además, hermanos, pareja o progenitor e hijo al revés',
  f"""SELECT DISTINCT k.subject,p.label,k.id,k.predicate||' and '||b.predicate||': '||o.label FROM claims k JOIN claims b ON b.standing=1 AND COALESCE(b.stance,'')<>'denies' AND ((b.subject=k.subject AND b.object=k.object) OR (b.subject=k.object AND b.object=k.subject))
      JOIN persons p ON p.id=k.subject JOIN persons o ON o.id=k.object WHERE {SAID} AND k.predicate IN ('father_of','mother_of')
      AND (b.predicate IN ('spouse_of','sibling_of','partner_of') OR b.predicate IN ('father_of','mother_of') AND (k.subject=b.object AND k.subject<k.object OR k.subject=b.subject AND k.predicate<b.predicate))"""),
 ('effect_before_cause','conflict','An answer, a cause or a continuation is dated the wrong way round','Una respuesta, una causa o una continuación tienen las fechas al revés',
  f"""SELECT a.id,a.title_es,k.id,k.predicate||' '||b.title_es||'. '||COALESCE(a.date_text,'?')||' and '||COALESCE(b.date_text,'?') FROM claims k JOIN events a ON a.id=k.subject JOIN events b ON b.id=k.object
      WHERE {SAID} AND (k.predicate='cause_of' AND COALESCE(b.date_end_to,b.date_to)<a.date_from OR k.predicate IN ('follows','responds_to','revokes','carries_out') AND COALESCE(a.date_end_to,a.date_to)<b.date_from)"""),
 ('far_apart_at_once','conflict',f'Somebody is in two places too far apart for the days between them ({LM.KM_A_DAY} km a day, before 1850)',f'Alguien está en dos lugares demasiado lejanos para los días que median ({LM.KM_A_DAY} km al día, antes de 1850)',None),
 ('parentage_circle','conflict','Somebody is their own ancestor','Alguien es antepasado de sí mismo',None),
 ('acquitted_and_punished','conflict','Acquitted and sentenced, or pardoned and executed, in the same case','En una misma causa consta la absolución y la pena, o el indulto y la ejecución',
  f"""SELECT DISTINCT k.subject,x.label,k.object,o.code||' and '||n.kind||' ('||n.state||')' FROM outcomes o JOIN claims k ON k.id=o.claim_id JOIN entities x ON x.id=k.subject JOIN claims b ON b.subject=k.subject AND b.object=k.object AND b.standing=1 JOIN penalties n ON n.claim_id=b.id
      WHERE {SAID} AND (o.code IN ('acquitted','dismissed') AND n.state IN ('ordered','confirmed','carried_out') OR o.code='pardoned' AND n.kind='death' AND n.state='carried_out')"""),
 ('maybe_same_but_different','conflict','Two records are proposed as perhaps one person, and their sex or years do not agree','Se propone que dos fichas quizá son una persona, y el sexo o los años no casan',
  f"""SELECT a.id,a.label,b.id,b.label||'. '||COALESCE(a.sex,'?')||' '||COALESCE(substr(a.birth_from,1,4),'?')||', '||COALESCE(b.sex,'?')||' '||COALESCE(substr(b.birth_from,1,4),'?')||COALESCE('. Our estimate: '||CAST(k.probability AS INTEGER),'')
      FROM claims k JOIN persons a ON a.id=k.subject JOIN persons b ON b.id=k.object WHERE {SAID} AND k.predicate='possibly_same' AND k.undermined IS NULL
      AND (a.sex IN ('male','female') AND b.sex IN ('male','female') AND a.sex<>b.sex OR a.death_to<b.birth_from OR b.death_to<a.birth_from OR {YEAR('a.birth_to')}+5<{YEAR('b.birth_from')} OR {YEAR('b.birth_to')}+5<{YEAR('a.birth_from')})"""),
 ('two_parents_written','disagreement','Two fathers or two mothers, both written in a source','Dos padres o dos madres, y a los dos los nombra una fuente',
  f"""SELECT p.id,p.label,NULL,k.predicate||': '||group_concat(DISTINCT q.label) FROM claims k JOIN persons p ON p.id=k.object JOIN persons q ON q.id=k.subject
      WHERE {SAID} AND k.predicate IN ('father_of','mother_of') AND COALESCE(k.tie_kind,'birth')='birth' AND k.basis='written' GROUP BY p.id,k.predicate HAVING COUNT(DISTINCT k.subject)>1"""),
 ('name_given_and_denied','disagreement','Somebody gives a person or a collective the name of a group, and somebody else denies it','Alguien da a una persona o a un colectivo el nombre de un grupo, y otra voz lo niega',
  """SELECT a.subject,x.label,b.value,'given by: '||group_concat(DISTINCT COALESCE(a.speaker,'not recorded'))||'; denied by: '||group_concat(DISTINCT COALESCE(b.speaker,'not recorded')) FROM claims a JOIN claims b ON b.subject=a.subject AND b.value=a.value JOIN entities x ON x.id=a.subject
      WHERE a.predicate='group' AND b.predicate='group' AND a.standing=1 AND b.standing=1 AND COALESCE(a.stance,'affirms')='affirms' AND b.stance='denies' GROUP BY a.subject,b.value"""),
 ('event_versions_differ','disagreement','The sources give more than one date, place or kind for an event','Las fuentes dan más de una fecha, lugar o clase para un suceso',
  "SELECT id,title_es,NULL,trim(CASE date_disputed WHEN 1 THEN 'date ' ELSE '' END||CASE place_disputed WHEN 1 THEN 'place ' ELSE '' END||CASE reality WHEN 'versions_differ' THEN 'whether it happened' ELSE '' END) FROM events WHERE standing=1 AND (date_disputed=1 OR place_disputed=1 OR reality='versions_differ')"),
 ('proposed_parent_beside_another','overreach','We propose a parent for somebody, and a source writes a parent with another name: the proposal needs another look','Proponemos un progenitor para alguien, y una fuente escribe otro con otro nombre: hay que volver a mirar la propuesta',None),
 ('parent_entered_twice','overreach','A parent written in a source by first name alone, and our proposal of who it was, stand as two people: do not count them as two','Un progenitor que la fuente nombra solo por el nombre de pila y nuestra propuesta de quién era constan como dos personas: no hay que contarlas dos veces',None),
 ('estimate_without_reasons','overreach','A figure of probability with no reason written beside it','Una cifra de probabilidad sin ninguna razón escrita',
  f"SELECT k.subject,x.label,k.id,k.predicate||COALESCE(' '||y.label,' '||k.value,'')||': '||CAST(k.probability AS INTEGER) FROM claims k JOIN entities x ON x.id=k.subject LEFT JOIN entities y ON y.id=k.object WHERE {SAID} AND k.probability IS NOT NULL AND k.arguments IS NULL"),
 ('group_only_from_us','overreach','A person has the name of a group only because we deduced it','Una persona tiene el nombre de un grupo solo porque lo deducimos nosotros',
  f"""SELECT k.subject,p.label,k.value,COUNT(*)||' claims, all ours' FROM claims k JOIN persons p ON p.id=k.subject WHERE {SAID} AND k.predicate='group' GROUP BY k.subject,k.value HAVING SUM(COALESCE(k.voice,'')<>'ours')=0"""),
 ('established_second_hand','overreach','An event is given as established, and nobody here has read its document: only a catalogue, an index or a study','Un suceso consta como establecido, y aquí nadie ha leído su documento: solo un catálogo, un índice o un estudio',
  f"""SELECT e.id,e.title_es,e.source_id,e.method FROM events e WHERE e.standing=1 AND e.reality='established' AND COALESCE(e.method,'') NOT IN {OF_THE_DOCUMENT}
      AND NOT EXISTS (SELECT 1 FROM claims k WHERE (k.subject=e.id OR k.object=e.id) AND k.standing=1 AND k.method IN {OF_THE_DOCUMENT})"""),
 ('death_not_stated','overreach','The death of a person is given, and the only ground is a charge, an order, a sentence, a rumour or a deduction','Consta la muerte de una persona, y solo la apoya una acusación, una orden, una sentencia, un dicho o una deducción',
  "SELECT id,label,NULL,death_basis||COALESCE(', '||substr(death_from,1,10),'') FROM persons WHERE death_basis IN ('alleged','charged','ordered','ruled','deduced')"),
 ('only_a_search_result','overreach','A claim that rests only on what a search engine showed','Una afirmación que solo descansa en lo que mostró un buscador',
  f"SELECT k.subject,x.label,k.id,k.predicate||COALESCE(' '||k.value,'') FROM claims k JOIN entities x ON x.id=k.subject WHERE {SAID} AND k.method='search' AND k.made_by='reader'"),
 ('words_not_of_the_document','overreach','A claim marked as supported by the words of its document, and those words are not marked as the document\'s','Una afirmación consta como apoyada por las palabras de su documento, y no consta que esas palabras sean del documento',
  f"""SELECT k.subject,x.label,k.id,k.predicate||COALESCE(' '||k.value,'') FROM claims k JOIN entities x ON x.id=k.subject WHERE {SAID} AND k.evidence='transcribed'
      AND NOT EXISTS (SELECT 1 FROM passage_links l JOIN passages t ON t.id=l.passage_id WHERE l.claim_id=k.id AND l.relation='supports' AND t.words_by='document')"""),
 ('quotation_of_another_document','overreach','A quotation that our report shows under the reference of another document','Una cita que nuestro informe pone bajo la referencia de otro documento',
  "SELECT COALESCE(u.claim_id,u.event_id),COALESCE(x.label,e.title_es),u.source_id,k.predicate FROM unverified_quotes u LEFT JOIN claims k ON k.id=u.claim_id LEFT JOIN entities x ON x.id=k.subject LEFT JOIN events e ON e.id=u.event_id WHERE u.why='in_the_row_of_another_source' AND (k.id IS NULL OR k.standing=1)"),
]
# What was thought of and is not looked for, and why
NOT_LOOKED_FOR=[
 ('Two trades at one time','Dos oficios a la vez','Many people had two trades, and papers name one or the other. A list would be nearly all noise.','Mucha gente tenía dos oficios, y los papeles nombran uno u otro. La lista sería casi toda ruido.'),
 ('An order given as carried out','Una orden dada por cumplida','The database already keeps them apart (`reality` of an event, `state` of a penalty). Whether a reader confused them can only be seen in the document.','La base ya los distingue (`reality` en los sucesos, `state` en las penas). Si quien leyó los confundió, solo se ve en el documento.'),
 ('Two readings that agree and are both wrong','Dos lecturas que coinciden y están mal','No program can see it. Only the document shows it.','Ningún programa puede verlo. Solo lo enseña el documento.')]

def km(a,b):
    p,q,r,s=map(math.radians,(a['lat'],a['lon'],b['lat'],b['lon']))
    return 12742*math.asin(math.sqrt(math.sin((r-p)/2)**2+math.cos(p)*math.cos(r)*math.sin((s-q)/2)**2))
def far_apart_at_once(c):
    rows=c.execute("""SELECT s.who_id,p.label,s.date_from,s.place,s.lat,s.lon,COALESCE(s.radius_km,0) AS radius,s.claim_id FROM stops s JOIN persons p ON p.id=s.who_id WHERE s.stands=1 AND s.was_there IN ('stated','implied')
      AND length(s.date_from)=10 AND s.date_from=s.date_to AND s.date_from<'1850' AND s.lat IS NOT NULL ORDER BY s.who_id,s.date_from,s.position""").fetchall()
    out=[]
    for a,b in zip(rows,rows[1:]):
        if a['who_id']!=b['who_id']: continue
        far=km(a,b)-a['radius']-b['radius']; days=(datetime.date.fromisoformat(b['date_from'])-datetime.date.fromisoformat(a['date_from'])).days
        if far>200 and far>LM.KM_A_DAY*(days+1): out.append((a['who_id'],a['label'],b['claim_id'],f"{a['place']}, {a['date_from']}; {b['place']}, {b['date_from']}: {far:.0f} km"))
    return out
def parentage_circle(c):
    up={}
    for r in c.execute(f"SELECT k.subject,k.object FROM claims k WHERE {SAID} AND k.predicate IN ('father_of','mother_of')"): up.setdefault(r['object'],set()).add(r['subject'])
    out=[]
    for k in up:
        seen,todo=set(),set(up[k])
        while todo:
            x=todo.pop()
            if x==k: out.append((k,c.execute('SELECT label FROM entities WHERE id=?',(k,)).fetchone()[0],None,'a circle of parents')); break
            if x not in seen: seen.add(x); todo|=up.get(x,set())
    return out
def proposed_parents(c,same_name):
    rows=c.execute(f"""SELECT o.id,o.label,k.id AS claim,k.predicate,p.label AS proposed,k.probability,group_concat(DISTINCT w.label) AS written FROM claims k JOIN persons o ON o.id=k.object JOIN persons p ON p.id=k.subject
      JOIN claims b ON b.object=k.object AND b.predicate=k.predicate AND b.subject<>k.subject AND b.standing=1 AND b.basis='written' AND COALESCE(b.tie_kind,'birth')='birth' AND COALESCE(b.stance,'')<>'denies'
      JOIN persons w ON w.id=b.subject WHERE {SAID} AND k.predicate IN ('father_of','mother_of') AND k.basis='inferred' GROUP BY k.id""").fetchall()
    words=lambda s:set() if s.startswith('[') else set(norm(s).split())
    return [(r['id'],r['label'],r['claim'],f"{r['predicate']}. Proposed: {r['proposed']}"+(f" (our estimate: {r['probability']:.0f})" if r['probability'] is not None else '')+f". Written: {r['written']}") for r in rows if bool(words(r['proposed'])&words(r['written']))==same_name]
BY_PROGRAM=dict(proposed_parent_beside_another=lambda c:proposed_parents(c,False),parent_entered_twice=lambda c:proposed_parents(c,True),far_apart_at_once=far_apart_at_once,parentage_circle=parentage_circle)

def reviewed():
    if not os.path.exists(REVIEWED): return {}
    with open(REVIEWED,encoding='utf-8') as f: return {(x['kind'],i):x for x in json.load(f) for i in x['cases']}
def find(c):
    """-> [{kind, class, en, es, cases: [{id, label, other, detail, looked_at}]}]. A case is known by its first and second identifiers"""
    seen=reviewed(); out=[]
    for code,cls,en,es,sql in CHECKS:
        cases=[]
        for i,label,other,detail in (BY_PROGRAM[code](c) if sql is None else c.execute(sql).fetchall()):
            r=seen.get((code,f'{i} {other}' if other else i)); case=dict(id=i,label=label,other=other,detail=detail)
            if r: case['looked_at']={k:r[k] for k in ('result','why','by','on')}
            cases.append(case)
        cases.sort(key=lambda x:(x['id'],x['other'] or '',x['detail'] or '')); out.append(dict(kind=code,**{'class':cls},en=en,es=es,cases=cases))
    return out
def line(k,x):
    r=x.get('looked_at'); return f"{k}  {x['id']}  {x['label']}  | {x['detail'] or ''}"+(f"  [{x['other']}]" if x['other'] else '')+(f"\n      looked at: {r['result']}. {r['why']}" if r else '')
def main(a):
    import find as F
    found=find(F.db())
    if a[:1]==['list'] and len(a)==2 and a[1] in {x['kind'] for x in found}:
        for x in found:
            if x['kind']==a[1]: print(x['en']); [print(line(x['kind'],y)) for y in x['cases']]; print(len(x['cases']),'cases')
    elif a[:1]==['about'] and len(a)==2:
        L=[line(x['kind'],y) for x in found for y in x['cases'] if a[1] in (y['id'],y['other'])]; print('\n'.join(L) or 'Nothing found on it. That does not mean that it is right.')
    elif not a:
        for x in found: print(f"{len(x['cases']):6}  {x['class']:13} {x['kind']:32} {x['en']}")
    else: sys.exit(__doc__)
if __name__=='__main__': main(sys.argv[1:])
