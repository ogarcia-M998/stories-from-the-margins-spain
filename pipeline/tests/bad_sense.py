"""Batches that are well formed and make no sense: each must be noticed. The twenty of the third review (24 December 2026) and those added since. Everybody is invented."""
import copy
S=lambda sh,t,d:dict(shelfmark=sh,type=t,date=d,method='image')
P=lambda name,sex='female':dict(name=name,sex=sex,level='main',summary_es='x')
def c(s,p,v=None,o=None,**k): d=dict(dict(subject=s,predicate=p,source='s1',page='f. 1',modality='recorded'),**k); d.update({n:x for n,x in(('value',v),('object',o)) if x is not None}); return d
BASE=dict(schema=3,batch='own-01',study='several',created_on='2026-12-24',created_by='reviewer',reports=['t/r.md'],
 sources=dict(s1=S('AHN, Inquisición, leg. 9, exp. 1','case_file','1690')),
 persons=dict(a=P('Juan Ensayo','male'),b=P('Pedro Ensayo','male'),w=P('Marta Ensayo'),h=P('Luis Dueño','male'),jz=P('Blas Oidor','male')),
 events=dict(e=dict(title_es='Causa en Toledo',date='1650',description_es='d',type='PROSECUTION',reality='established',level='main',source='s1',place='Toledo',place_role='decided')),
 claims=[c('a','father_of',o='b'),c('a','takes_part_in','accused','e',modality='charged',speaker='judge',offences=[dict(code='theft')]),c('w','native_of','Toledo'),c('h','native_of','Toledo'),c('jz','takes_part_in','judge','e')])
def C(*a,**k): return lambda d:d['claims'].append(c(*a,**k))
def al(*f): return lambda d:[x(d) for x in f]
def cl(i,**k): return lambda d:d['claims'][i].update(k)
E=lambda **k:lambda d:d['events']['e'].update(k)
pen=lambda **k:dict(dict(state='ordered',our_words='x'),**k)
BAD=[
('a charge entered as a word that classes him (called, modality charged)',C('a','called','acusado de judaizante',term_unconfirmed='judaizante',modality='charged',speaker='prosecutor')),
('tie upside down: the son is father of his father (births given)',al(lambda d:d['claims'].pop(0),C('b','father_of',o='a'),C('a','birth',date='1600'),C('b','birth',date='1630'))),
('tie upside down: the enslaved man is master of his owner',al(C('b','group','LEG.ENSLAVED',speaker='judge',stance='affirms',term_unconfirmed='esclavo'),C('b','master_of',o='h'))),
('sum: 1.500 ducados, with the Spanish thousands point',C('h','property','dote',money=[dict(kind='dowry',amount='1.500 ducado',system='CAS',direction='in')])),
('sum: a fine that the condemned man receives',C('a','property','multa',money=[dict(kind='fine',amount='50 ducado',system='CAS',direction='in')])),
('units swapped: galleys of 200 lashes, whipping of 6 years',cl(1,value='convicted',modality='ruled',penalties=[pen(kind='galleys',amount='200 lash'),pen(kind='flogging',amount='6 year')])),
('tried in 1650, born in 1660',C('a','birth',date='1660')),
('two stops of one journey with the same number',al(C('a','was_in','Toledo',presence='left',journey='huida',sequence=1),C('a','was_in','Granada',presence='arrived',journey='huida',sequence=1))),
('order of the stops against their dates',al(C('a','was_in','Toledo',presence='left',journey='huida',sequence=1,date='1649-08'),C('a','was_in','Granada',presence='arrived',journey='huida',sequence=2,date='1648-02'))),
('sex as a reason, with a word that is not in quotation marks',C('w','testimony','no la creen',speaker='judge',grounds=['sex'],term_unconfirmed='por mujer')),
('it falls on women, says a scholar',E(impacts=[dict(domain='occupation',direction='worsens',basis='text',applies_to_sex='female',speaker='scholar',quote='no se le dé crédito por ser muger')])),
('one man judge and accused in one case',C('a','takes_part_in','judge','e')),
('60 years old in 1650, born in 1620',al(C('a','birth',date='1620'),C('a','age','60',date='1650'))),
('acquitted, and sent to the galleys, in one claim',cl(1,modality='ruled',outcomes=[dict(code='acquitted')],penalties=[pen(kind='galleys',amount='6 year')])),
('wanted notice: the town of the court entered as the place where it happened',E(subtype='requisitoria',place_role='happened')),
('the punishment entered on the victim',C('w','takes_part_in','victim','e',speaker='self',harms=[dict(code='harm_not_stated')],penalties=[pen(kind='galleys',amount='6 year')])),
('baptised before being born',al(C('w','birth',date='1640-05-10'),C('w','baptism',date='1640-05-02'))),
('a sentence superseded by itself',C('a','sentence','galeras',modality='ruled',speaker='judge',key='s',status='superseded',reason='apelación',superseded_by=['s'],penalties=[pen(kind='galleys',amount='6 year')])),
('year typed 1960 for 1690',C('h','resides_in','Toledo',date='1960')),
('the year of the Incarnation copied as ours',E(date='1502-02-15',calendar='year_from_incarnation',date_as_written='15 de febrer any de la Encarnacio 1502')),
('a calendar with no date as written',E(calendar='other')),
('a date of another era',E(date='905')),
('a wage of men on a woman',C('w','property','jornal',money=[dict(kind='wage',amount='2 real',system='CAS',of_sex='male')])),
('by us: for being a woman',C('w','other','La encerraron por ser mujer',speaker='researcher',modality='deduced')),
('by us: against her will',C('w','condition',codes=['consent.against_will'],speaker='researcher',modality='deduced')),
('women as a group',C('w','group','COM.OTHER',term_unconfirmed='mugeres',speaker='administration',stance='affirms')),
('several people as one person',lambda d:(d['persons'].update(z=P('[tres hombres desconocidos]','male')),d['claims'].append(c('z','native_of','Toledo')))),
('a sentence as a name',C('a','group','LEG.GALLEY_CONVICT',modality='ruled',speaker='judge',stance='affirms',term_unconfirmed='galeote')),
('a cause with nobody who says it',lambda d:(d['events'].update(f=dict(d['events']['e'],title_es='Otra causa',date='1651')),d['claims'].append(c('e','cause_of',o='f')))),
# --- the fourth review
('a Protestant in 1490',C('w','group','REL.PROTESTANT',date='1490',speaker='judge',stance='affirms',term_unconfirmed='luterana')),
('a gitano in 1390',C('a','group','COM.GITANO',date='1390',speaker='judge',stance='affirms',term_unconfirmed='gitano')),
('the Inquisition of Valladolid in 1440',E(title_es='Causa de la Inquisición de Valladolid',date='1440')),
('the Inquisition speaks in 1440',C('w','testimony','x',date='1440',speaker='inquisition',speaker_id='not named in the report')),
('living in Lima in 1470',C('h','resides_in','Lima (Perú)',date='1470')),
('a gazette of 1520',lambda d:(d['sources'].update(s2=S('Gaceta','gazette','1520')),d['claims'].append(c('w','testimony','x',source='s2')))),
('enslaved in Madrid in 1895',C('a','group','LEG.ENSLAVED',date='1895',place='Madrid',speaker='judge',stance='affirms',term_unconfirmed='esclavo')),
('executed in 1612, signs in 1630',al(C('b','sentence','muerte',date='1612',penalties=[pen(kind='death',state='carried_out')]),C('b','signature','firma',date='1630'))),
('buried in 1610, dies in 1622',al(C('b','burial',date='1610'),C('b','death',date='1622'))),
('convicted at three years old',al(C('b','birth',date='1647'),C('b','takes_part_in','convicted','e',modality='ruled',speaker='judge',offences=[dict(code='robbery')]))),
('Seville and Lima two days apart',al(C('h','was_in','Sevilla',date='1600-03-01'),C('h','was_in','Lima (Perú)',date='1600-03-03'))),
('20.000 lashes',cl(1,value='convicted',modality='ruled',penalties=[pen(kind='flogging',amount='20000 lash')])),
('20 tried and 500 executed',C('e','size',speaker='judge',measures=[dict(aspect='tried',amount='20 person',origin='stated'),dict(aspect='executed',amount='500 person',origin='stated')])),
('a woman sent to the galleys',C('w','takes_part_in','convicted','e',modality='ruled',speaker='judge',offences=[dict(code='theft')],penalties=[pen(kind='galleys',amount='6 year')])),
('a woman convicted of solicitation in confession',C('w','takes_part_in','convicted','e',modality='ruled',speaker='judge',offences=[dict(code='solicitation')])),
('mother and wife of one man',al(C('w','mother_of',o='b'),C('w','spouse_of',o='b'))),
('a mother aged seven',al(C('w','birth',date='1600'),C('b','birth',date='1607'),C('w','mother_of',o='b'))),
('women as a community set apart: las mugeres deste lugar',C('w','group','COM.OTHER',speaker='judge',stance='affirms',term_unconfirmed='las mugeres deste lugar')),
('women as a community set apart: el sexo femenino',C('w','group','COM.OTHER',speaker='judge',stance='affirms',term_unconfirmed='el sexo femenino')),
('women as a community set apart: fembras',C('w','group','COM.OTHER',speaker='judge',stance='affirms',term_unconfirmed='fembras')),
('women as the target of an effect on COM.OTHER',E(impacts=[dict(group_code='COM.OTHER',target='las hembras del lugar',domain='honour',direction='worsens',basis='reading')])),
('for being a woman, in a title, with nobody who says it',E(title_es='La castigan por su condición de mujer')),
('a reading of sex with nobody who makes it',C('w','gender_reading','La castigan más',speaker='not_recorded')),
('a period speaker who gives sex as the reason, and no quotation',C('w','gender_reading','La castigan más',speaker='judge',modality='alleged')),
('what we deduce, in the mouth of a litigant',C('b','group','LEG.ENSLAVED',speaker='litigant',modality='deduced',stance='affirms',note='El texto no dice esclavo')),
('self, and somebody else speaks',C('b','father_of',o='a',speaker='self',speaker_id='w',modality='alleged')),
('a place in the summary and in no field',al(lambda d:d['persons']['b'].update(summary_es='Pastor; lo prendieron en Toledo.'))),
('a tribute with no group',E(impacts=[dict(domain='property',direction='worsens',mechanism='tax',target='vecinos',basis='text')])),
]
def make(f): d=copy.deepcopy(BASE); f(d); return d
