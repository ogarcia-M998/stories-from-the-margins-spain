"""The free wording of a trade -> codes that can be counted. OURS, made by these rules, and marked so (basis = rule): the claim keeps its own words.
One wording can give several codes ("lañador y quincallero"). What no rule knows gets no code and is listed in audit/. A reader's code goes in data/trades.json: {"wording as entered": ["code", …]}."""
import re
from lib import *
R=[('hardware_seller',r'qu?in(?:c|qu)[ia]?ll?[ae][a-z]*|quinqu?i?ll[a-z]*|quincall[a-z]*|buhoner[oa]s?|mercachifles?|agujeter[oa]s?'),
('street_seller',r'ambulan[a-z]*|pregonero de|vend[a-z]* (?:por|en) (?:las )?calles?|florista|viandante|marchantes?|merchantes?|marcader|expendedor[a]?'),
('shopkeeper',r'tender[oa]s?|botiguer[oa]s?|tienda|lencer[oa]s?|vendedor[a]?s?|vend[ea]n?|venta de'),
('merchant',r'mercader[a]?(?:es)?|merchader|comerciantes?|negociantes?|traficantes?|tratantes?|factor|asegurador|armador|corredor(?:es)? de'),
('livestock_dealer',r'chalan(?:es|a)?|cuatropea|tratantes? en (?:caballeri|ganado)[a-z]*|tratante en caballerias'),
('metal_worker',r'hojalater[oa]s?|latoner[oa]s?|calderer[oa]s?|lanador[a]?(?:es)?|estaner[oa]s?|herrer[oa]s?|cerrajer[oa]s?|cuchiller[oa]s?|afilador(?:es)?|amolador(?:es)?|alambrer[oa]s?|dorador|herrador(?:es)?|espader[oa]s?|armer[oa]s?|campaner[oa]s?|componedor(?:es)?|estafer[oa]|fundidor'),
('goldsmith',r'plater[oa]s?|orfebre|joyer[oa]s?|lapidari[oa]'),
('basket_and_sieve_maker',r'cester[oa]s?|cedacer[oa]s?|esparter[oa]s?|peiner[oa]s?|canaster[oa]s?|siller[oa]s?|cordoner[oa]s?|soguer[oa]s?|paraguer[oa]s?|alpargater[oa]s?|sombrerer[oa]s?|albarder[oa]s?|baster[oa]s?'),
('textile_worker',r'tejedor[a]?(?:es|as)?|sastres?|costurer[oa]s?|bordador[a]?s?|tundidor|tintorer[oa]s?|perayle|pelaires?|cardador[a]?(?:es)?|hilander[oa]s?|calceter[oa]s?|vellud?er[oa]s?|jubeter[oa]s?|roper[oa]s?|labores de su sexo|encajer[oa]s?|seder[oa]s?|torcedor[a]?'),
('leather_worker',r'zapater[oa]s?|curtidor(?:es)?|zurrador|pellejer[oa]s?|guarnicioner[oa]s?|guanter[oa]s?'),
('wood_and_building',r'carpinter[oa]s?|albanil(?:es)?|cuber[oa]s?|tornero|entallador|canter[oa]s?|yeser[oa]s?|aserrador(?:es)?|pintor[a]?(?:es)?|vidrier[oa]s?|cristaler[oa]s?|calafate|teje?ro|escultor'),
('food_trade',r'panader[oa]s?|horner[oa]s?|carnicer[oa]s?|taberner[oa]s?|moliner[oa]s?|cociner[oa]s?|pasteler[oa]s?|confiter[oa]s?|mesoner[oa]s?|venter[oa]s?|aguador[a]?|pescader[oa]s?|hospeder[oa]'),
('soap_wax_and_other_goods',r'jaboner[oa]s?|cerer[oa]s?|estamper[oa]s?|impresor[a]?|librer[oa]s?|vaser[oa]s?|alfarer[oa]s?'),
('farmer',r'labrador[a]?(?:es)?|hortelan[oa]s?|caser[oa]s?|ganader[oa]s?|vinader[oa]s?'),
('herder',r'pastor[a]?(?:es)?|vaquer[oa]s?|porquer[oa]s?|cabrer[oa]s?|mayoral de(?:l)? ganado|ovejer[oa]s?|yeguer[oa]s?'),
('labourer',r'jornaler[oa]s?|peon(?:es)?|trabajador[a]?(?:es)?|segador[a]?(?:es)?|cavador[a]?(?:es)?|bracer[oa]s?|miner[oa]s?|lavader[oa]s? de lana|emplead[oa] de la fabrica|esquilador(?:es)?|lenador[a]?'),
('servant',r'criad[oa]s?|sirvient[ea]s?|lacayos?|pajes?|moz[oa]s?|asalariad[oa]s?|cocher[oa]s?|doncella|ama(?: de)?|dueña|despenser[oa]|camarer[oa]|lavander[oa]s?'),
('wet_nurse',r'ama de (?:cria|leche)|nodriza'),
('midwife',r'parter[oa]s?|comadres?|comadrona'),
('healer_without_licence',r'saludador[a]?(?:es)?|curander[oa]s?|ensalmador[a]?|herbolari[oa]s?|curador[a]? de|desaojador[a]?|algebrista'),
('physician_or_surgeon',r'medic[oa]s?|cirujan[oa]s?|barber[oa]s?|protomedico|boticari[oa]s?|albeitar(?:es)?|enfermer[oa]s?|hospitaler[oa]s?'),
('sailor',r'mariner[oa]s?|pilotos?|grumetes?|maestre de|patron de|comitre|navegante|barquer[oa]s?|pescador(?:es)?'),
('soldier',r'soldad[oa]s?|artiller[oa]s?|capitan(?!ia)|alferez|sargento|milicianos?|fusiler[oa]s?|tambor|teniente de caballos|coronel|escopeter[oa]s?|maestre de campo'),
('galley_rower',r'plaza en la galera|galeote|remero|forzado'),
('carrier',r'arrier[oa]s?|carreter[oa]s?|trajiner[oa]s?|correo|muler[oa]s?|ganapan'),
('clergy',r'presbiter[oa]|clerig[oa]s?|sacerdote|^(?:el |un )?cura$|^(?:el |un )?cura (?:de|y|del|en|prop|teniente|beneficiado|econ)(?! (?:pechos|mal|los|las|la|el|enferm|llag|herid))|teniente (?:de )?cura|cura de almas|cura parroco|parroc[oa]|canonig[oa]|capellan|obispo|arzobispo|abad(?:esa)?|vicario|rector de|domero|acolito|dean|prior[a]?|racionero|beneficiado|prebendado|arcediano'),
('religious',r'frailes?|monj[ae]s?|franciscan[oa]s?|jesuita|capuchin[oa]s?|agustin[oa]s?|dominic[oa]s?|ermitan[oa]s?|beatas?|mercedari[oa]|carmelita|sor|santer[oa]'),
('rabbi_or_alfaqui',r'rabi(?:no)?|alfaqui|sinagoga|iman'),
('inquisition_office',r'inquisidor(?:es)?|(?:de|del) (?:la )?(?:inquisicion|santo oficio)|calificador'),
('judge_or_official',r'alcaldes?|corregidor(?:es)?|oidor(?:es)?|juez(?:ces)?|regidor(?:es)?|regente|gobernador|virrey|asistente de|presidente de|fiscal|alguacil(?:es)?|alcaide|jurad[oa]s?|merino|adelantado|consul|administrador|receptor|tesorero|arrendatario|veedor|secretario|cacique|encomendero|preboste|bayle|baile|consejero|visitador|protector'),
('lawyer_or_notary',r'abogad[oa]s?|escriban[oa]s?|notari[oa]s?|procurador[a]?(?:es)?|letrad[oa]s?|doctor en leyes|licenciad[oa]|bachiller|solicitador'),
('teacher_or_scholar',r'maestr[oa] de (?:escuela|ninos|primeras)|estudiantes?|escolar|preceptor|catedratic[oa]|ayo|interpretes?|cronista|poeta|doctor'),
('player_or_musician',r'comediant[ea]s?|autor[a]? de comedias|juglar[a]?(?:es|as)?|musico|cantor[a]?|titiriter[oa]s?|danzante|bailador[a]?|torero|gaiter[oa]'),
('executioner_or_crier',r'verdugos?|ejecutor de la justicia|pregoner[oa]s?'),
('beggar',r'pordioser[oa]s?|mendig[oa]s?|limosner[oa]s?|pobre ambulante'),
('sex_seller',r'ramera|mujer publica|prostituta|del partido|cortesana'),
('hunter',r'cazador(?:es)?|monter[oa]'),
('no_trade',r'sin oficio|ningun[oa]|no tiene oficio|sin ocupacion')]
RX=[(k,re.compile(rf'\b(?:{p})\b')) for k,p in R]
def trades(v):
    """-> codes, by rule"""
    t=norm(v); o=[k for k,r in RX if r.search(t)]
    if 'hardware_seller' in o or 'livestock_dealer' in o: o=[k for k in o if k not in('shopkeeper','merchant') or re.search(r'\btender[oa]s?\b|\btienda|\bmercader',t)]
    if 'wet_nurse' in o: o=[k for k in o if k!='servant']
    if 'inquisition_office' in o: o=[k for k in o if k not in('judge_or_official','lawyer_or_notary')]
    if 'sailor' in o and 'maestre de campo' in t: o.remove('sailor')
    return o
