#!/usr/bin/env python3
"""python3 tools/provenance.py [--json]   Where everything in this database comes from, how it was read and who has checked it.
Counts the public database and nothing else, so anybody can make docs/PROVENANCE.md again and compare."""
import sys,os,json,gzip,sqlite3,tempfile,re,collections
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
# The first words of a shelfmark, for the archives and series that appear most. The database has no field yet for the archive that holds a document.
HOUSES=[('Gaceta de Madrid (BOE, historical collection)',r'(gaceta|gazeta) de madrid'),('Archivo General de Simancas',r'ags\b|archivo general de simancas'),('Archivo Histórico Nacional',r'ahn\b|archivo hist[oó]rico nacional'),('Real Chancillería de Valladolid',r'archv\b|real chanciller[ií]a de valladolid|archivo de la real chanciller'),('Archivo de la Corona de Aragón',r'aca\b|archivo de la corona de arag'),('Archivo General de Indias',r'agi\b|archivo general de indias'),('Archivo General de Navarra',r'agn\b|archivo general de navarra|archivo real y general de navarra'),('Archivo Histórico de la Nobleza',r'ahnob\b'),('Archivo Histórico Diocesano de San Sebastián, and the parish index of Euskadi',r'ahdss\b|registros sacramentales de euskadi|[ií]ndice sacramental'),('Diocesan archive of Palencia',r'adpalencia\b'),('Archives départementales, France',r'ad ?64\b|ad gers\b|ad ?\d\d\b'),('Municipal archive of Errenteria',r'archivo municipal de errenteria'),('Provincial historical archives',r'archivo hist[oó]rico provincial|ahp'),('Boletines Oficiales de provincia',r'bop\b|bolet[ií]n oficial de la provincia')]
METHOD=dict(image='Read on an image of the document',blind_rereading='Read twice on the image, the second time without seeing the first, as the report says',ocr='Read in text made by a machine (OCR) from print',htr='Read in text made by a machine from handwriting',catalogue="Only the archive's own description",index='Only an index',study='Only a modern study or edition',search='Only the results of a search')
EVID=dict(transcribed='The words that support it are here and support it',passage_not_judged='Words of the document are linked, but nobody has judged whether they support it',quote_unverified='A quotation was given, and no report at hand shows it word for word',no_transcription_yet='No transcription yet: only the page or image',described='Words of a cataloguer, an index or a study, not of the document',inferred='Our deduction, marked as such')
def count(c):
    q=lambda s:c.execute(s).fetchall(); one=lambda s:q(s)[0][0]; D={}
    D['release']=one("SELECT value FROM meta WHERE key='release'")
    D['statements']={'all':one('SELECT COUNT(*) FROM claims'),**{dict(reader='entered from a reading',builder='worked out by the program from other fields',decision='from a decision, with its reason').get(a,a):n for a,n in q('SELECT made_by,COUNT(*) FROM claims GROUP BY 1 ORDER BY 2 DESC')}}
    D['how_read']={a or 'not_stated':n for a,n in q("SELECT method,COUNT(*) FROM claims WHERE made_by='reader' GROUP BY 1 ORDER BY 2 DESC")}
    D['support']={a:n for a,n in q("SELECT evidence,COUNT(*) FROM claims WHERE made_by='reader' GROUP BY 1 ORDER BY 2 DESC")}
    D['support_by_way']={f'{a or "not_stated"}|{b}':n for a,b,n in q("SELECT method,evidence,COUNT(*) FROM claims WHERE made_by='reader' GROUP BY 1,2")}
    D['linked_to_words']=one('SELECT COUNT(DISTINCT claim_id) FROM passage_links WHERE claim_id IS NOT NULL'); D['quotations_nobody_has_found_again']=one('SELECT COUNT(*) FROM unverified_quotes')
    D['speaker']={'named or given by kind':one("SELECT COUNT(*) FROM claims WHERE made_by='reader' AND speaker IS NOT NULL AND speaker<>'not_recorded'"),'nobody wrote down who says it':one("SELECT COUNT(*) FROM claims WHERE made_by='reader' AND (speaker IS NULL OR speaker='not_recorded')")}
    D['people']={a or 'not_stated':n for a,n in q('SELECT verification,COUNT(*) FROM persons GROUP BY 1 ORDER BY 2 DESC')}
    D['sources']={'all':one('SELECT COUNT(*) FROM sources'),'with a link':one('SELECT COUNT(*) FROM sources WHERE url IS NOT NULL'),'without a link':one('SELECT COUNT(*) FROM sources WHERE url IS NULL')}
    D['source_types']={a or 'not_stated':n for a,n in q('SELECT type,COUNT(*) FROM sources GROUP BY 1 ORDER BY 2 DESC')}
    H=collections.defaultdict(lambda:[0,0,0]); C={s:(n,i) for s,n,i in q("SELECT source_id,COUNT(*),SUM(method IN ('image','blind_rereading')) FROM claims WHERE made_by='reader' GROUP BY 1")}
    for i,s in q('SELECT id,shelfmark FROM sources'):
        h=next((n for n,r in HOUSES if re.match(r,(s or '').lower())),'Everything else: books, articles, press and other archives'); H[h][0]+=1; H[h][1]+=C.get(i,(0,0))[0]; H[h][2]+=C.get(i,(0,0))[1] or 0
    D['archives']={k:dict(sources=v[0],statements=v[1],read_on_image=v[2]) for k,v in sorted(H.items(),key=lambda x:-x[1][0])}
    D['documents_known_through_another']=one('SELECT COUNT(DISTINCT reference) FROM primary_sources')
    D['passages']={'all':one('SELECT COUNT(*) FROM passages'),**{f'{a}|{b}':n for a,b,n in q('SELECT words_by,read_from,COUNT(*) FROM passages GROUP BY 1,2 ORDER BY 3 DESC')}}
    D['second_readings_compared']={a:n for a,n in q('SELECT result,COUNT(*) FROM passage_checks GROUP BY 1')}
    D['corrections']={'all':one('SELECT COUNT(*) FROM corrections'),**{a or 'not_stated':n for a,n in q('SELECT cause,COUNT(*) FROM corrections GROUP BY 1 ORDER BY 2 DESC')}}
    D['standing']={a:n for a,n in q('SELECT status,COUNT(*) FROM claims GROUP BY 1 ORDER BY 2 DESC')}
    D['readings_of_arguments_accepted_by_a_person']=one("SELECT COUNT(*) FROM argument_readings WHERE state='accepted' AND checked_by IS NOT NULL"); D['places']={'all':one('SELECT COUNT(*) FROM places'),'compared with a gazetteer':one('SELECT COUNT(*) FROM places WHERE checked=1')}
    D['searches']={'all':one('SELECT COUNT(*) FROM searches'),'with the number of units read':one('SELECT COUNT(*) FROM searches WHERE units_read IS NOT NULL')}
    return D
def text(D):
    f=lambda n:f'{n:,}'; pc=lambda n,t:f'{100*n/t:.0f}%' if t and 100*n/t>=1 or not n else 'under 1%'; r=D['statements']['entered from a reading']
    def table(h,R): return ['| '+' | '.join(h)+' |','|'+'---|'*len(h)]+['| '+' | '.join(map(str,x))+' |' for x in R]+['']
    o=[f'# Where the data comes from: release {D["release"]}','','*Made by `python3 tools/provenance.py`, which counts the public database and nothing else. Do not edit by hand. The same figures are in `releases/<release>/provenance.json`.*','',
     '**In short.** AI models read the documents, entered them and summarised them, under human direction. **No person has compared this data with the documents as a whole.** '+f'Of the {f(r)} statements entered from a reading, {pc(D["how_read"].get("image",0)+D["how_read"].get("blind_rereading",0),r)} were read on an image of the document. Of all {f(D["statements"]["all"])} statements, {f(D["linked_to_words"])} are linked to words copied from a source, and for {f(D["support"].get("transcribed",0))} it has been judged that those words support them. For the rest you have the shelfmark, the page or image, and usually a link.','',
     'To follow one statement: `python3 tools/find.py show H-…` gives its source, its page, the words copied, who speaks and what was corrected.','',
     '## Who made each statement','']+table(('Statements','How many'),[(k,f(v)) for k,v in D['statements'].items()])
    o+=['## How it was read','','Only statements entered from a reading. "Read on an image" means that a model looked at the picture of the page. It does not mean that a person checked it.','']+table(('Code in `method`','Meaning','Statements','Share'),[(f'`{k}`',METHOD.get(k,k),f(v),pc(v,r)) for k,v in D['how_read'].items()])
    o+=['## What supports it','']+table(('Code in `evidence`','Meaning','Statements','Share'),[(f'`{k}`',EVID.get(k,k),f(v),pc(v,r)) for k,v in D['support'].items()])+[f'{f(D["quotations_nobody_has_found_again"])} quotations are listed in `unverified_quotes`, each with the reason.','']
    ways=list(D['how_read']); ev=list(D['support']); o+=['### Both together','']+table(('Read',*[f'`{x}`' for x in ev]),[(f'`{w}`',*[f(D['support_by_way'].get(f'{w}|{x}',0)) for x in ev]) for w in ways])
    o+=['## Who says it','']+table(('Speaker','Statements'),[(k,f(v)) for k,v in D['speaker'].items()])
    o+=['## From which archives','','Grouped by the first words of the shelfmark, by this program. The database has no field yet for the archive that holds each document, so small archives are in the last row. More papers from one archive mean that we read more there, and not that more happened there.','']+table(('Archive or series','Sources','Statements','Of them, read on image'),[(k,f(v['sources']),f(v['statements']),pc(v['read_on_image'],v['statements'])) for k,v in D['archives'].items()])
    o+=['## Kinds of source','']+table(('Kind','Sources'),[(f'`{k}`',f(v)) for k,v in D['source_types'].items()])+[f'{f(D["sources"]["with a link"])} of {f(D["sources"]["all"])} have a link. {f(D["sources"]["without a link"])} have only their reference. {f(D["documents_known_through_another"])} documents are known only through somebody who cites them (`primary_sources`).','']
    o+=['## Words copied from documents','']+table(('Whose words','Taken from','Passages'),[(*[f'`{x}`' for x in k.split('|')],f(v)) for k,v in D['passages'].items() if k!='all'])+['The words of a modern edition or study belong to somebody else: only the reference is here (`text_state`).','']
    o+=['## People, by their best source','']+table(('Code in `persons.verification`','People'),[(f'`{k}`',f(v)) for k,v in D['people'].items()])
    s=D['second_readings_compared']; o+=['## What has been checked, and by whom','',
     f'- **By a person:** {D["readings_of_arguments_accepted_by_a_person"]} readings of arguments were accepted by the owner of the project (`argument_readings.checked_by`). Nothing else records a check by a person.',
     f'- **Two readings of one passage, compared:** {sum(s.values())}. They agree in {s.get("agrees",0)} and differ in {s.get("differs",0)}. The difference is written in `passage_checks`. It is too few to give a rate of error.',
     '- **Statements against our own reading reports, by an AI model, on 23 December 2026:** 257 taken at random, with 6 errors (2%) and 19 inaccuracies (7%), all corrected. It compares with the report, not with the manuscript, and it was done on the first version. What was added later has not had such a check.',
     '- **Two AI coders with the same documents and the same guide, on 24 December 2026:** they agreed on 26% to 68% of the codes, depending on the field. The guide was mended afterwards. The agreement has not been measured again.',
     f'- **Places:** {f(D["places"]["compared with a gazetteer"])} of {f(D["places"]["all"])} are marked as compared with a gazetteer. The rest have coordinates from the memory of an AI model.','',
     '## Corrections','',f'{f(D["corrections"]["all"])} corrections are kept in the table `corrections`, with the value before, the value after and the reason.','']+table(('Cause','Corrections'),[(f'`{k}`',f(v)) for k,v in D['corrections'].items() if k!='all'])+table(('Standing of statements (`status`)','Statements'),[(f'`{k}`',f(v)) for k,v in D['standing'].items()])
    o+=['## What this report cannot say','',f'- **What we did not read.** `searches` has {D["searches"]["all"]} searches, and only {D["searches"]["with the number of units read"]} say how many units were read. No count here shows how common anything was.','- **How many errors there are.** Nobody has measured it against the documents. `docs/BLANK_SPACES.md` says what is missing and why.','- **Which exact model read each early batch.** See `docs/AI_METHOD.md`.','']
    return '\n'.join(o)
def load():
    t=tempfile.NamedTemporaryFile(suffix='.sqlite',delete=False); t.write(gzip.decompress(open(R+'data/marginalia-public.sqlite.gz','rb').read())); t.close()
    try: return count(sqlite3.connect(t.name))
    finally: os.unlink(t.name)
if __name__=='__main__': D=load(); print(json.dumps(D,ensure_ascii=False,indent=1) if '--json' in sys.argv else text(D),end='' if '--json' not in sys.argv else '\n')
