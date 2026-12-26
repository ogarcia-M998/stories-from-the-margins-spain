import json,re,os
B='literatura-gitanos-judios-chuetas-01'; OUT='/home/user/stories-from-the-margins-spain-db/contributions/'+B; os.makedirs(OUT,exist_ok=True)
AO='https://archive.org/details/'
W=[]; D=[]; P=[]; C=[]; X=[]; Q=[]
def ed(key,work,ident,title,place,printer,year,kind,imgs,holder,note,rf='image'): D.append(dict(key=key,work=work,title=title,place=place,printer=printer,year=year,edition_kind=kind,url=AO+ident,page_images_es=imgs,opened_on='2026-12-26',read_from=rf,reuse='free',holder=holder,note_es=note))
def ps(key,edition,page,image,text,rf='image'): P.append(dict(key=key,edition=edition,page=page,image=image,text=text,read_from=rf))
def ch(key,work,name,kind,sex,es,en,pages,**k): C.append(dict(key=key,work=work,name=name,kind=kind,sex=sex,summary_es=es,summary_en=en,pages=pages,**k))
def ep(work,order,tes,ten,wes,wen,place,pk,role,pages,**k): X.append(dict(key=f'{work}-e{order:02d}',work=work,order=order,title_es=tes,title_en=ten,what_es=wes,what_en=wen,place=place,place_kind=pk,place_role=role,pages=pages,**k))
def po(passage,words,voice,about,use,ges,gen,speaker=None,groups=None,named=None,race=None,sure=3,**k):
    work=next(d['work'] for d in D if d['key']==next(p['edition'] for p in P if p['key']==passage)); n=sum(q['work']==work for q in Q)+1
    r=dict(key=f'{work}-p{n:02d}',work=work,passage=passage,words=words,voice_in_work=voice,about=about,name_use=use,gist_es=ges,gist_en=gen,sure=sure,found_by=1)
    if speaker: r['speaker']=speaker
    if groups: r['groups']=groups
    if named: r['group_named']=named
    if race: r['race_word']=race
    Q.append({**r,**k})
GI,JU,XU=['COM.GITANO'],['REL.JEW'],['COM.XUETA']
exec(open('/tmp/work/g/git.py').read()); exec(open('/tmp/work/g/rest.py').read())
L=[dict(what='Primera publicación en prensa de «La rosa de pasión»',why_es='La edición leída es de 1871, póstuma. No se ha encontrado en una fuente la fecha ni el periódico de la primera publicación.',seen_in='Búsqueda del 26-12-2026, sin confirmar'),
 dict(what='Primera publicación de «Asamblea general»',why_es='La edición leída es la segunda, de 1883. Falta la fecha de la primera.',seen_in='Búsqueda del 26-12-2026, sin confirmar'),
 dict(what='Gustavo Adolfo Bécquer, Obras, tomo II (archive.org, obrasdegustavoab02bc): «tu endiablada raza de hechiceras»',why_es='Un texto literario dice raza de unas mujeres acusadas de brujas. Se vio en el texto de máquina; no se ha leído la pieza.',seen_in=AO+'obrasdegustavoab02bc'),
 dict(what='Serafín Estébanez Calderón, Escenas andaluzas: «legítima raza mora», dicho del bolero',why_es='Raza aplicada a un baile. Visto en el texto de máquina, p. 36 o 37; no se ha leído la pieza.',seen_in=AO+'escenasandaluzas00estb')]
J=dict(schema=1,batch=B,created_by='claude-opus-5-6',created_on='2026-12-26',model='claude-opus-5-6',reports=[B+'/report.md'],notes='First record of literary works. Nothing here is a person, an event, a claim or a source of the database.',works=W,editions=D,passages=P,characters=C,episodes=X,portrayals=Q,leads=L)
json.dump(J,open(OUT+'/works.json','w'),ensure_ascii=False,indent=1); open(OUT+'/works.json','a').write('\n')
# ---- report
R=open('/tmp/work/g/head.md').read()
meta={'cuesta':'novelasexemplare00cerv','schevill':'novelasexemplare01cervuoft','fortanet':'AU405','sempere':'losmuertosmandan00blas','guirnalda':'gloria00prez','dubrull':'escenasandaluzas00estb'}
keep='identifier title creator contributor publisher date description call_number language imagecount subject notes references licenseurl possible-copyright-status copyright-evidence oclc-id identifier-ark openlibrary_edition publicdate'.split()
R+='\n## Las fichas de los ejemplares\n\nCopiadas de archive.org el 26 de diciembre de 2026. Se dejan fuera los datos técnicos del escaneo y los nombres de quienes lo hicieron.\n'
for d in D:
    m=json.load(open(f'/tmp/work/{meta[d["key"]]}.meta.json'))['result']; R+=f'\n### {d["title"]} ({d["year"]})\n\n- **Enlace:** {d["url"]}\n- **Página e imagen:** {d["page_images_es"]}\n- **Nota:** {d["note_es"]}\n'
    for k in keep:
        v=m.get(k)
        if v: v='; '.join(v) if isinstance(v,list) else v; v=re.sub(r'\s+',' ',re.sub(r'<[^>]+>|&lt;|&gt;',' ',v)).strip(); R+=f'- {k}: {re.sub(r"[^ ]+@[^ ]+","",v)}\n'
R+='\n## Los pasajes\n\nTranscritos de la imagen, salvo donde se dice otra cosa. Se escribe *s* por la ese larga. Las abreviaturas se desarrollan entre paréntesis. «[…]» marca lo que se ha saltado.\n'
wt={w['key']:w for w in W}
for w in W:
    R+=f'\n### {w["author"]}, «{w["title"]}»\n'
    for p in P:
        d=next(d for d in D if d['key']==p['edition'])
        if d['work']==w['key']: R+=f'\n**{p["page"]}, imagen n{p["image"]}** ([abrir]({d["url"]}/page/n{p["image"]}))'+(' (texto de máquina, sin ver la imagen)' if p['read_from']=='ocr' else '')+'\n\n> '+p['text'].replace('\n','\n> ')+'\n'
R+='\n## Lo que pasa en cada obra\n'
nm={c['key']:c['name'] for c in C}
for w in W:
    R+=f'\n### {w["title"]}\n\n{w["summary_es"]}\n\n'
    for e in X:
        if e['work']==w['key']: R+=f'{e["order"]}. **{e["title_es"]}** ({e["place"]}; {e["pages"]}). {e["what_es"]}\n'
    R+='\nPersonajes:\n\n'
    for c in C:
        if c['work']==w['key']: R+=f'- **{c["name"]}** ({c["pages"]}). {c["summary_es"]}'+(f' {c["turns_out_es"]}' if c.get('turns_out_es') else '')+'\n'
R+=open('/tmp/work/g/tail.md').read()
R+='\n## Todas las veces que sale «raza»\n\nTexto de máquina, sin corregir, de los siete textos buscados. Sirve para saber dónde mirar. Solo los usos que están en «Los pasajes» se han visto en la imagen.\n'
for l in open('/tmp/work/raza.txt'):
    l=l.rstrip()
    if l.startswith('## '): a=l[3:].split(); R+=f'\n### {a[0]}: {a[2]} veces\n\n'
    elif l: R+=re.sub(r'\s+',' ',l.strip()).replace('*','').replace('<','')+'\n' if l.strip().startswith('-') else ''
t=open('/tmp/work/AU405.txt').read(); i=t.find('LA ROSA DE PASI'); f=t.find('EL BESO',i); t=re.sub(r'\n\s*\n+','\n',t[i:f]); t=re.sub(r'[-¬]\s*\n\s*','',t); t=re.sub(r'\s+',' ',t)
R+='\n## «La rosa de pasión», texto completo\n\nTexto de máquina del ejemplar de 1871, sin corregir. Para citar, use la imagen.\n\n```text\n'+'\n'.join(__import__('textwrap').wrap(t,140))+'\n```\n'
open(OUT+'/report.md','w').write(R)
