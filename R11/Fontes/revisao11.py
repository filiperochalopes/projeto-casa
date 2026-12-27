"""R11 • revisão não destrutiva, executar com a cópia da casa R10 em segundo plano."""
import bpy,json,math,random,sys,time
from pathlib import Path
from mathutils import Vector,Matrix
from math import *
src=Path(__file__).resolve().parent
if (src/'revisao.py').exists():
    W=src;out=src.parent/'Recriacao11'
    assert not (out/'Casa-Sitio-R11.blend').exists()
else:
    W=src;out=src.parents[1]/'outputs/R11';src=out/'Fontes'
for q in ['Perspectivas','Fontes']:(out/q).mkdir(exist_ok=True,parents=True)
assert bpy.app.background and bpy.data.filepath.endswith('Casa-Sitio-R10.blend') and len(bpy.data.scenes)==14
sc=next(s for s in bpy.data.scenes if s.name.startswith('01 '))
bpy.context.window.scene=sc;B,T,M,R,L,I,FX,LL=list(sc.collection.children)
t0=time.time();random.seed(516);U=random.uniform;pick=random.choice
base=(src/'Base/casa.py').read_text().splitlines()
defs=(src/'revisao.py').read_text().splitlines()
for a,b in [(16,40),(44,64)]:exec('\n'.join(defs[a-1:b]),globals())
def names(g,pre):return [o for o in g.objects if o.name.startswith(pre)]
def join(g,ob):
    if not g.objects.get(ob.name):g.objects.link(ob)
def mat(n,h,r=.45,metal=0):return material('20  '+n,h,r,metal)
och=mat('Marcador | âmbar','da822e',.32,.33)
enam=mat('Aço | verde profundo','243c39',.41,.44)
zinc=mat('Zinco | degraus','a4ada8',.35,.67)
fundo=mat('Prancha | marfim','efece4',.91)
sew=mat('Esgoto sanitário | vasos','b54e23')
sleeve=mat('Uniões | esgoto','853619')
cin=mat('Cozinha, banho e serviço','027d84')
darkcin=mat('Uniões | cinzas','055059')
vapor=mat('Ventilação | estudo','704680')
frag=mat('Brita | seção','7f807c',.87)
liner=mat('Impermeabilização','293c3f',.79)
sand=material('20  Areia lavada','c8a16d',.9,0,('f4d49e',7,.005,94))
def post(n,ma,x,y,z,Z,d=.05):
    return cb(n,ma,x,y,(z+Z)/2,d,d,Z-z,.003)
def pins(p,q,m,prefix,rad=.017):
    v=Vector(q)-Vector(p);d=v.normalized()
    for u in (.10,.90):
        z=Vector(p)+v*u
        rod(prefix,m,z-d*.016,z+d*.016,rad,k=20)
def architectural(s,camname,pt,to,lens=32,scale=None):
    s.camera=camera(camname,pt,to,s.collection,lens,scale)
    s.render.resolution_x=1920;s.render.resolution_y=1080
def studio(s,target,r):
    s.world=scene(3).world
    for k,v,energy,tone in [('principal',(.45,-.68,1.31),46,(1,.91,.78)),('lateral',(-1.12,.32,.79),24,(.76,.85,1))]:
        lightAt('R11 | '+k,Vector(target)+Vector(v)*r,target,energy*r*r,.82*r,s.collection,color=tone)
    s.view_settings.exposure=-.27
roofgroup=child(R,'C 04')
back=[o for o in roofgroup.objects if o.name.startswith('Torre • frente') and o.location.y>0]
assert len(back)==2
for o in back:drop(o)
old=next(o for o in roofgroup.objects if o.name=='Plataforma');drop(old)
C=roofgroup
wall('Torre • sul com vão de serviço','X',-.675,4.20,7.45,7.59,9.85,[(6.35,7.38,7.59,9.664)])
box('Suporte reservado • caixa',steel,5.105,6.535,.165,1.579,8.366,8.44,.01)
for yv in (.172,1.568):
    cb('Apoio proposto • compatibilizar',steel,5.3775,yv,8.317,2.355,.093,.102,.004)
    cb('Pé do suporte • compatibilizar',steel,6.493,yv,7.929,.074,.077,.678,.005)
gA=col('C 06   •   Acesso externo | patamar e escada fixa',R)
for x in [6.373,7.357]:cb('Batente • serviço',enam,x,-.685,8.626,.046,.18,2.072,.004)
cb('Travessa • serviço',enam,6.865,-.683,9.64,1.011,.18,.049,.004)
cb('Porta técnica • abrir para dentro',enam,6.865,-.662,8.607,.929,.069,2.008,.007)
for k in range(12):cb('Veneziana • ventilação',steel,6.867,-.709,9.098+k*.035,.741,.042,.027,.004)
for z in [7.783,8.469,9.556]:cyl('Dobradiça',zinc,7.324,-.715,z-.062,.124,.014)
cb('Placa • fecho',zinc,6.475,-.711,8.6,.061,.026,.217,.005)
ln('Trinco • manutenção',zinc,(6.48,-.768,8.63),(6.62,-.768,8.63),.018)
cyl('Núcleo de chave',brass,6.476,-.73,8.506,.042,.017)
cb('Soleira',zinc,6.865,-.73,7.6,1.014,.204,.019)
# O patamar avança sobre o recuo do beiral. O eixo da escada fica fora da grelha.
X=5.51;yl=-2.425;Z=7.59
for y in [-.918,-2.189]:cb('Patamar • bordo',enam,6.074,y,Z-.088,2.943,.098,.126,.005)
for x in (4.68,5.537,6.456,7.466):
    cb('Patamar • viga',enam,x,-1.532,Z-.133,.079,1.534,.173,.004)
    cb('Ancoragem | reserva de espaço',enam,x,-.188,6.624,.179,.075,.582,.007)
    bar('Mão francesa | estudo',enam,(x,-.223,6.413),(x,-2.208,7.412),.084,.087)
a=Batch()
for j in range(84):
    x=4.605+.035*j;a.box(x,x+.014,-2.244,-.748,Z-.05,Z)
for j in range(12):
    y=-2.224+j*.131;a.box(4.61,7.53,y,y+.012,Z-.048,Z-.017)
a.end('Patamar • piso metálico vazado',zinc,.0015)
def gard(x,y,x1,y1):
    p=Vector((x,y,Z));q=Vector((x1,y1,Z));d=q-p;nt=ceil(d.length/.97)
    bar('Rodapé | contenção',enam,p+Vector((0,0,.071)),q+Vector((0,0,.071)),.036,.14)
    for k in range(nt+1):
        a=p+d*k/nt;post('Guarda-corpo | pilar',enam,a.x,a.y,Z,Z+1.115)
    for k in range(1,ceil(d.length/.105)):
        a=p+d*k/ceil(d.length/.105);cyl('Guarda-corpo | varão',enam,a.x,a.y,Z+.14,.972,.009)
    ln('Corrimão do patamar',enam,(*p[:2],Z+1.124),(*q[:2],Z+1.124),.029)
for seg in [(4.64,-.82,4.64,-2.208),(7.494,-.82,7.494,-2.208),(4.64,-2.208,5.126,-2.208),(5.895,-2.208,7.494,-2.208)]:gard(*seg)
for z in (Z+.22,Z+.59,Z+1.04):ln('Portinhola • retorno automático',och,(5.146,-2.19,z),(5.861,-2.19,z),.024)
for x in (5.158,5.842):cyl('Portinhola | quadro',och,x,-2.19,Z+.179,.895,.022)
for x in (X-.289,X+.289):
    post('Escada fixa | longarina',enam,x,yl,2.272,7.641,.063)
    pipe('Desembarque • pega-mão',enam,[(x,yl,7.372),(x,yl,7.74),(X+(x-X)*1.32,yl,8.041),(X+(x-X)*1.32,yl,8.685),(X+(x-X)*1.32,-2.209,8.712)],.027)
    for z in (3.175,4.56,5.886,7.206):
        cb('Travessa • afastamento',enam,x,(yl-.155)/2,z,.063,-yl-.155,.079,.004)
        bar('Contraventamento',enam,(x,-.182,z-.596),(x,yl+.113,z),.058,.062)
        cb('Fixação • alvenaria | posição indicativa',enam,x,-.191,z-.306,.137,.067,.79,.006)
        for z1 in (z+.023,z-.612):ln('Parafuso',zinc,(x,-.229,z1),(x,-.246,z1),.016)
for j in range(19):
    z=2.37+.29*j
    rod('Degrau fixo • serrilhado',zinc,(X-.294,yl,z),(X+.294,yl,z),.018,k=20)
    for u in (-.23,.23):rod('Anel • degrau',enam,(X+u-.01,yl,z),(X+u+.01,yl,z),.021)
# Reserva de guia de proteção, sem dimensionamento de suporte ou trava-quedas.
post('Guia • proteção contra queda a especificar',zinc,X,yl+.044,2.332,Z+.03,.041)
for x in (X-.288,X+.288):
    cb('Engate • extensão removível',och,x,yl,2.341,.086,.085,.17,.007)
    ln('Engate • pino',zinc,(x,yl-.061,2.34),(x,yl+.059,2.34),.014)
glock=col('C 07   •   Bloqueio inferior | painel com chave',R)
cb('Painel liso | acesso restrito',enam,X,yl-.072,3.243,.704,.041,1.844,.009)
for x in (X-.345,X+.345):cb('Aba de proteção',enam,x,yl+.017,3.243,.026,.191,1.844,.007)
for z in (2.485,3.98):cyl('Painel | dobradiça',zinc,X+.34,yl-.101,z,.116,.015)
cb('Sinalização | serviço',och,X,yl-.094,3.772,.357,.008,.099,.006)
ln('Bloqueio | chave',brass,(X-.276,yl-.102,3.179),(X-.276,yl-.134,3.179),.031)
# Configuração de manutenção. O trecho inferior não aparece no uso normal.
ext=bpy.data.collections.new('MT 01   •   Módulo inferior | apenas manutenção');C=ext
for x in (X-.289,X+.289):
    post('Módulo • longarina de encaixe',enam,x,yl,-.15,2.314,.06)
    cb('Módulo • base | piso firme',dark,x,yl,-.113,.11,.184,.075,.006)
for k in range(8):
    z=.05+.29*k;rod('Módulo • degrau',zinc,(X-.29,yl,z),(X+.29,yl,z),.019)
C=gA
box('Base de serviço • fora da grelha',anti,4.862,6.167,-3.482,-1.728,-.251,-.141,.014)
note('Acesso')

# Suíte I para casal. A cena 11 continua com as duas duchas da suíte D.
C=child(M,'M 10')
for o in list(C.objects):
    if o.name.startswith(('Ducha •','Misturador.','Fixação de ducha','Apoio para frascos','Frasco','Tampa')):continue
    drop(o)
C.name='M 10   •   I | imersão de casal e ducha'
enamel=bpy.data.materials['17  Banheira | branco mineral']
pad=mat('Apoios de nuca | sálvia','4e6158',.63)
trim=mat('Champagne acetinado','bc945d',.34,.71)
sx,sy=.775,1.20
def signed(v,n):return copysign(abs(v)**n,v)
prof=[(.549,.81,.008),(.578,.839,.018),(.597,.862,.034),(.604,.867,.061),(.633,.917,.204),(.669,.947,.534),(.675,.95,.578),(.673,.949,.599),(.662,.941,.611),(.62,.899,.611),(.604,.883,.603),(.596,.877,.589),(.589,.871,.541),(.566,.796,.315),(.53,.648,.162),(.51,.574,.129),(.491,.552,.118),(.439,.506,.105),(.275,.317,.105)]
ct=128;aa=Batch()
for j,(rx,ry,z) in enumerate(prof):
    for i in range(ct):
        a=i*2*pi/ct;aa.v.append((sx+rx*signed(cos(a),.472),sy+ry*signed(sin(a),.472),2.95+z))
    if j:
        for i in range(ct):
            p=(j-1)*ct+i;q=(j-1)*ct+(i+1)%ct;aa.f.append((p,q,q+ct,p+ct));aa.i.append(0)
aa.f.extend([tuple(reversed(range(ct))),tuple(range(len(aa.v)-ct,len(aa.v)))]);aa.i.extend([0,0])
tub=aa.end('Banheira dupla | 1,90 × 1,35 m',enamel,smooth=True)
tub['Lugares']=2;tub['Finalidade']='Estudo de volume. Confirmar dimensões internas do produto e peso de uso.'
for j,x in enumerate((.483,1.067),1):
    cb('Encosto %d • apoio de nuca'%j,pad,x,.428,3.529,.414,.176,.135,.062).rotation_euler.x=-.29
    cb('Apoio %d • costas inclinadas'%j,enamel,x,.586,3.345,.483,.114,.427,.05).rotation_euler.x=-.524
    for v in [.586,.852,1.302,1.749]:
        for t in (-1,1):
            side=sx+t*(.55 if v>.697 and v<1.71 else .52)
            if j==1:
                rod('Duo | aro interno',inox,(side-.018*t,v,3.319),(side+.007*t,v,3.319),.044,k=24)
                rod('Duo | difusor',steel,(side-.021*t,v,3.319),(side-.019*t,v,3.319),.02,k=18)
    for i in (-1,1):cyl('Duo | comando',trim,x+.064*i,2.069,3.555,.018,.033)
cyl('Duo | válvula',inox,sx,1.554,3.055,.008,.055)
# Misturador recuado no lado da janela, fora da circulação
cyl('Duo | misturador',trim,.061,1.27,2.957,.82,.024)
pipe('Duo | bica',trim,[(.061,1.27,3.76)]+[(.061+.082*(1-cos(i*pi/16)),1.27,3.76+.082*sin(i*pi/16)) for i in range(1,9)]+[(.342,1.27,3.842),(.342,1.27,3.786)],.017)
ln('Duo | alavanca',trim,(.062,1.275,3.678),(.064,1.442,3.72),.011)
box('Ducha da suíte | piso',wet,2.25,3.20,.014,1.35,2.954,2.957)
cb('Ducha | divisória',clear,2.257,.689,3.996,.014,1.34,2.08)
cb('Ducha | soleira',inox,2.257,.689,2.963,.024,1.34,.017)
cb('Ducha | fixo frontal',clear,3.131,1.355,3.996,.136,.014,2.08)
for xx in (2.257,3.063):cyl('Ducha | perfil',inox,xx,1.355,2.957,2.085,.007)
cb('Ralo | ducha',inox,2.725,1.226,2.958,.813,.055,.006)
def reframe(n,title,p,to,lns,shift):
    c=next(t.camera for t in sc.timeline_markers if t.frame==n)
    c.name='F%02d   •   '%n+title;c.location=V(p);c.rotation_euler=(V(to)-V(p)).to_track_quat('-Z','Y').to_euler();c.data.lens=lns;c.data.shift_y=shift
    next(t for t in sc.timeline_markers if t.frame==n).name=title
reframe(17,'Casal | janela e box',(3.242,2.927,4.561),(.911,1.127,3.819),15.9,.028)
reframe(36,'Casal | dois encostos',(1.576,2.948,4.977),(.783,1.212,3.361),18,.015)
note('Suíte de casal')

# T-Evap. A representação das camadas e as dimensões são para leitura espacial.
drop(next(o for o in sc.objects if o.name=='TEvap • leito'))
tea=col('L 17   •   TEvap | bacia enterrada',L)
far=col('TE 01   •   Metade de corte',tea)
near=coll('TE 02   •   Fechamento',tea)
Xc=31.2
rr=random.Random(9321)
for dir0 in (-1,1):
    C=far if dir0<0 else near
    left,right=(30,31.20) if dir0<0 else (31.20,32.40)
    def span1(a,b):return sorted((Xc+dir0*a,Xc+dir0*b))
    box('TE | radier de referência',con,left,right,-18,-10,-1.784,-1.662,.003)
    box('TE | fundo impermeável',liner,left,right,-17.90,-10.10,-1.662,-1.65)
    box('TE | lateral',con,*span1(1.10,1.2),-18,-10,-1.662,-.063,.004)
    box('TE | membrana',liner,*span1(1.088,1.10),-17.90,-10.10,-1.662,-.102)
    box('TE | cabeceira',con,*span1(0,1.10),-18,-17.90,-1.662,-.063)
    box('TE | membrana sul',liner,*span1(0,1.10),-17.9,-17.888,-1.662,-.102)
    for z,Z,side in [(-1.662,-1.40,0),(-1.40,-1.22,.085),(-1.22,-.063,0)]:
        box('TE | cabeceira de entrada',con,*span1(side,1.1),-10.10,-10,z,Z)
        box('TE | impermeabilização lateral',liner,*span1(side,1.1),-10.112,-10.10,z,Z)
    # Galeria longitudinal e peças vazadas
    box('TE | enchimento drenante',stone,*span1(.326,1.088),-17.888,-10.112,-1.65,-1.15)
    a=Batch()
    for j in range(34):
        v=-17.78+j*.221
        for k in range(11):
            r0=k*pi/22;r1=(k+1)*pi/22
            a.add([(Xc+dir0*rad*cos(t),u,-1.49+rad*sin(t)) for u in (v,v+.192) for rad,t in ((.26,r0),(.326,r0),(.326,r1),(.26,r1))],ff,0)
        a.box(*span1(.26,.326),v,v+.192,-1.65,-1.49)
    a.end('TE | galeria de recepção em arco',dark,.003)
    for j,(name,mat0,z,Z) in enumerate([('brita',frag,-1.15,-.85),('areia',sand,-.85,-.55),('solo vegetal',soil,-.55,-.15)]):
        ob=box('TE | '+name,mat0,*span1(0,1.088),-17.888,-10.112,z,Z)
        ob['Espessura em estudo (m)']=Z-z
    box('TE | acabamento lateral',anti,*span1(1.068,1.22),-18.018,-9.982,-.082,-.026,.008)
    for y in [-18,-10.12]:box('TE | acabamento de topo',anti,*span1(0,1.069),y,y+.123,-.082,-.026,.007)
    # Texturas volumétricas na face de corte
    if dir0<0:
        aa=Batch()
        for j in range(5):
            for k in range(96):
                u=-17.82+k*.0803+rr.uniform(-.021,.021);z=-1.121+j*.058+rr.uniform(-.014,.014);r=rr.uniform(.026,.054)
                aa.add([(31.224,u,z),(31.179,u,z),(31.195,u-r,z),(31.197,u,z-r*.73),(31.194,u+r,z),(31.193,u,z+r*.73)],[(0,2,3),(0,3,4),(0,4,5),(0,5,2),(1,3,2),(1,4,3),(1,5,4),(1,2,5)],rr.randrange(len(rocks)))
        aa.end('TE | agregado exposto',rocks)
        for y in (-17.62,-10.52):
            cyl('TE | ponto de inspeção',steel,30.965,y,-1.455,1.459,.057)
            cyl('TE | tampa removível',och,30.965,y,-.018,.069,.079)
    for k in range(6):
        x=Xc+dir0*rr.uniform(.17,.86);y=-17.47+k*1.383
        for j in range(8):
            a=j*2.3999
            pipe('TE | raízes',wood,[(x,y,-.16),(x+cos(a)*.052,y+sin(a)*.062,-.29),(x+.114*cos(a),y+.231*sin(a),-.495)],.006)
# Assentamentos simbólicos dos círculos existentes de águas cinzas
grey1=col('L 18   •   Círculos de bananeiras | volumes de referência',L)
for j,(x,y) in enumerate([(-12.7,16),(16.5,15),(-10.92,-3.21)],1):
    cyl('CB%d | projeção sob plantio'%j,soil,x,y,-1.221,1.068,1.427,1.764,k=56)
    for q in range(14):
        a=rr.uniform(0,6.283);r=rr.uniform(.125,.87);u=x+r*cos(a);v=y+r*sin(a)
        ln('CB%d | preenchimento visual'%j,bark,(u-.411,v-.363,-.236),(u+.34,v+.15,-.14),.028)
note('Corte TEvap')

# Rede tridimensional de estudo. Nós coincidentes nos entroncamentos.
sectors={};routes=[];points=[]
for code,name in [('N','Vasos | rede comum'),('E','Exterior | TEvap'),('G','Águas cinzas | banho e lavabo'),('C','Pias e lavanderia | gordura'),('B','Social B | único'),('I','Suíte I | banheira de casal'),('A','Social A | dividido'),('D','Suíte D | duas duchas'),('V','Ventilação | reserva'),('S','Subsolo | espera técnica')]:
    sectors[code]=bpy.data.collections.new('HS '+code+'   •   '+name)
def line11(section,name,cat,points0,r=None):
    global C
    C=sectors[section]
    p=[Vector(t) for t in points0]
    if r is None:r={'n':.055,'g':.039,'v':.031,'s':.036}[cat]
    m,m1={'n':(sew,sleeve),'g':(cin,darkcin),'v':(vapor,frame),'s':(och,frame)}[cat]
    ob=pipe(name,m,points0,r)
    ob['Rede']=section;ob['Status']='Reserva de percurso | confirmar cotas, conexões e diâmetros'
    routes.append([section,name,cat,points0])
    for j,t in enumerate(p):
        if j and j<len(p)-1:
            orb('Joelho • '+name,m1,*t,r*1.119,r*1.119,r*1.119,k=12)
        if j:
            u=p[j-1];v=(t-u).normalized()
            for z in [u+v*.089,t-v*.089] if (t-u).length>.32 else [(u+t)/2]:
                rod('Luva • '+name,m1,z-v*.029,z+v*.029,r*1.215,k=16)
    return ob
def shaft(code,name,x,y,z,cat='n',r=.283):
    global C
    C=sectors[code]
    points.append([code,name,x,y,z,cat])
    cyl(name+' | volume de inspeção',con,x,y,z-.119,-z-.04,r,k=36)
    cyl(name+' | aro',steel,x,y,-.175,.047,r+.023,k=36)
    cyl(name+' | tampa',zinc,x,y,-.131,.022,r-.029,k=36)
    cyl(name+' | identificação',sew if cat=='n' else cin,x,y,-.109,.009,r*.291,k=36)
def n(code,name,*p):line11(code,name,'n',p)
def g(code,name,*p):line11(code,name,'g',p)
# Quedas de vasos, tributários acima e sob o piso
J=(4.364,.438,-.377);K=(7.033,4.064,-.49);O=(11.239,8.317,-.624)
n('N','N01 • Q1',(1.45,.39,.105),(1.45,.39,-.331),J)
n('N','N02 • sanitário da suíte',(3.925,.402,3.045),(3.925,.402,2.746),(4.364,.438,2.72),J)
n('N','N03 • lavabo da galeria',(8.2,6.462,3.045),(8.2,6.462,2.738),(7.033,6.462,2.692),(7.033,6.462,-.458),K)
n('N','N04 • coletor sob o térreo',J,(4.364,4.064,-.441),K,(11.239,4.064,-.562),O,(13.802,8.317,-.677))
n('B','B • vaso do social',(9.55,8.317,.107),(9.55,8.317,-.588),O)
n('A','A • dois vasos',(8.75,8.317,.107),(8.75,8.317,-.56),(10.05,8.317,-.595),O)
n('A','A • ramal direito',(10.05,8.317,.107),(10.05,8.317,-.595))
extpts=[(13.802,8.317,-.677),(13.802,-.16,-.81),(13.802,-8.567,-.969),(22.506,-8.567,-1.119),(31.20,-8.567,-1.263),(31.2,-10.631,-1.313)]
n('E','N05 • saída até a câmara',*extpts)
for j,pt in enumerate(extpts[:-1],1):shaft('E','CI %02d'%j,*pt)
# cinzas de banho, novo ralo da banheira e duchas
GS=(2.49,1.484,2.738);U1=(2.49,1.77,-.367);U2=(7.214,4.408,-.534);U3=(10.176,8.91,-.68)
g('I','I • banheira para dois',(.775,1.554,3.057),(.775,1.554,2.763),GS)
g('I','I • ducha',(2.725,1.226,2.96),(2.725,1.226,2.757),GS)
g('D','D • ralo do box duplo',(1.59,1.22,2.96),(1.59,1.22,2.752),GS)
g('G','G01 • cubas da suíte',(.999,3.306,3.695),(.999,3.306,2.803),(2.49,3.306,2.77),GS)
g('G','G02 • cuba da direita',(2.49,3.306,3.695),(2.49,3.306,2.77))
g('G','G03 • queda do banho',GS,(2.49,1.77,2.706),U1)
g('G','G04 • banho Q1',(.443,.55,.018),(.443,.55,-.275),(2.09,1.49,-.328),U1)
g('G','G05 • lavatório Q1',(2.09,1.49,.699),(2.09,1.49,-.328))
g('G','G06 • lavatório superior',(8.438,7.284,3.72),(8.438,7.284,2.772),(8.826,7.284,2.75),(8.826,7.284,-.571),(10.176,7.284,-.635))
g('G','G07 • tronco das cinzas',U1,(2.49,4.408,-.424),U2,(10.176,4.408,-.596),(10.176,7.284,-.635),U3,(13.858,8.91,-.754),(13.858,14.13,-.848),(16.5,15,-.916))
shaft('G','CG 01',13.858,8.91,-.754,'g');shaft('G','CG 02',13.858,14.13,-.848,'g')
g('B','B • cubas',(7.55,8.215,.76),(7.55,8.215,-.39),(8.39,8.215,-.42),(8.412,8.91,-.5),U3)
g('B','B • segunda cuba',(8.39,8.215,.76),(8.39,8.215,-.42))
g('B','B • ralo do box',(11.06,8.045,.012),(11.06,8.045,-.434),(11.06,8.91,-.54),U3)
for u,v in [(7.41,7.76),(11.385,11.0)]:
    g('A','A • lavatório '+str(u),(u,9.42,.76),(u,9.42,-.397),(v,8.91,-.45),U3)
    g('A','A • box '+str(u),(v,8.41,.009),(v,8.41,-.381),(v,8.91,-.45))
# Pias, gordura e lavanderia. Não usar o círculo vizinho ao lago.
g('C','G08 • gourmet',(-.492,1.4,.811),(-.492,1.4,-.471),(-1.762,1.4,-.492),(-1.762,8.71,-.644),(-2.684,10.952,-.701))
g('C','G09 • pia da cozinha',(.321,8.71,.816),(.321,8.71,-.594),(-1.762,8.71,-.644))
shaft('C','CGD • gordura',-2.684,10.952,-.701,'g',.32)
g('C','G10 • pós-gordura',(-2.684,10.952,-.701),(-3.797,11.658,-.729),(-4.92,11.792,-.759),(-11.36,11.792,-.896),(-12.7,16,-.966))
g('C','G11 • lavanderia',(-.529,2.45,.395),(-.529,2.45,-.302),(-3.767,2.45,-.405),(-3.767,10.81,-.585),(-4.92,11.792,-.759))
shaft('C','CG 03',-4.92,11.792,-.759,'g');shaft('C','CG 04',-11.36,11.792,-.896,'g')
# Posição indicativa das prumadas, sem perfurar os módulos solares no modelo
for name,x,y,z,Z in [('V1',4.364,.438,2.72,6.844),('V2',7.033,6.462,2.692,5.81)]:
    line11('V',name+' | estudo de ventilação','v',[(x,y,z),(x,y,Z)])
# Bombeamento da oficina a compatibilizar. Sem encaminhamento para área de cultivo.
for n0,pts in [('Oficina',[(9.41,8.96,-2.281),(9.41,8.96,-3.35),(4.15,9.378,-3.421)]),('Garagem',[(5.74,16.947,-2.95),(5.74,16.947,-3.298),(4.15,9.378,-3.421)]),('Espera • recalque',[(4.15,9.378,-3.421),(4.15,9.378,-.762)])]:
    line11('S',n0,'s',pts)
cyl('Poço técnico | reserva',con,4.15,9.378,-3.636,.62,.337)
cyl('Espera | destino a estudar',och,4.15,9.378,-.79,.08,.057)
# Visibilidade separada em cada cena. Apenas as cenas técnicas exibem as linhas coloridas.
def bundle(n,keys):
    gn=bpy.data.collections.new(n)
    for key in keys:gn.children.link(sectors[key])
    return gn
full=bundle('HS 00   /   Redes | principal B + I','NEGCBIVS')
alt=bundle('HS 01   /   Redes | alternativas A + D','NEGCADVS')
for s0,gn in [(sc,full),(scene(8),full),(scene(10),bundle('HS 02   /   Redes | A + I','NEGCAIVS')),(scene(11),bundle('HS 03   /   Redes | B + D','NEGCBDVS'))]:
    s0.collection.children.link(gn)
    bpy.context.window.scene=s0;bpy.context.view_layer.update()
    bpy.context.view_layer.layer_collection.children[gn.name].exclude=True
bpy.context.window.scene=sc
(out/'Fontes/redes.json').write_text(json.dumps(dict(routes=routes,points=points),ensure_ascii=False,indent=2))
note('Redes')

# Vistas sem alteração do roteiro das 38 câmeras principais
def vista15():
    s15=variant('15   •   Fundos | acesso fechado',[B,T,M,R,L,I,LL])
    noTrees=duplicate(L,'MT 04   •   Implantação | recorte da vista sul')
    for cc in list(noTrees.children):
        if cc.name.startswith(('L 05','L 10')):noTrees.children.unlink(cc)
    s15.collection.children.unlink(L)
    s15.collection.children.link(noTrees)
    architectural(s15,'Fundos | bloqueio',(10.7,-16.2,5.36),(5.751,-.696,4.76),26)
    s16=variant('16   •   Torre | porta e patamar',[B,T,M,R,L,I,LL])
    architectural(s16,'Patamar | torre',(3.72,-6.773,9.72),(6,-.912,8.317),31)
    for s in (s15,s16):lightAt('Fundos | rebatimento',(5.14,-7.841,9.19),(6.01,-.46,6.882),1285,7,s.collection,color=(1,.933,.799))
    little=bpy.data.collections.new('MT 02   •   Torre sem fachada | corte')
    for o in roofgroup.objects:
        if not o.name.startswith(('Torre • sul','Torre • chapim','Torre | pingadeira')):join(little,o)
    for o in gA.objects:
        if not o.name.startswith(('Porta técnica','Veneziana','Dobradiça','Placa • fecho','Núcleo','Trinco','Aba')):join(little,o)
    sm=variant('20   •   Serviço | módulo encaixado',[little,ext])
    architectural(sm,'Módulo de acesso',(13.31,-15.31,8.12),(5.986,-.531,4.72),scale=19.71)
    col('MT 03   •   Referência de fachada',sm.collection)
    wall('Referência • parede sul','X',-.075,4.356,7.54,-.15,7.43)
    studio(sm,(5.91,-1.06,5.2),7.2)
    sm.render.resolution_x=1120;sm.render.resolution_y=1660;sm.camera.data.ortho_scale=12.46
    ss=variant('21   •   Torre | caixa e boiler em corte',[little,ext])
    architectural(ss,'Torre | interior',(10.513,-10.32,11.871),(5.89,.145,8.53),scale=7.283)
    studio(ss,(5.86,-.762,7.93),4)
    return s15
s15=vista15()

# Cortes e plantas técnicas ilustradas
def tag(txt,x,y,z,size,ma=enam,vert=False):
    f=bpy.data.curves.new('Identificação • '+txt,'FONT');f.body=txt;f.align_x='CENTER';f.align_y='CENTER';f.size=size;f.extrude=.001
    f.materials.append(ma);o=obj(txt,f,(x,y,z))
    if vert:o.rotation_euler.z=pi/2
    return o
cut=variant('17   •   TEvap | corte subterrâneo',[far])
C=col('MT 05   •   Entrada e vegetação em corte',cut.collection)
rod('N05 | entrada da câmara',sew,(31.2,-8.921,-1.277),(31.2,-10.631,-1.313),.07)
for yy in (-9.193,-9.792,-10.31):
    rod('Luva | entrada',sleeve,(31.20,yy,-1.303),(31.2,yy+.094,-1.301),.083)
for o in names(sc,'Bananeira'):
    if 29.8<o.location.x<32.5 and 10<o.location.y<18:join(C,o)
box('Base • corte',fundo,16,46,-30,5,-1.973,-1.786)
architectural(cut,'Corte longitudinal',(42.21,-9.31,3.61),(31.106,-13.76,-.014),scale=11.59)
studio(cut,(31.12,-13.952,-.71),7.47)
lightAt('Corte | luz rasante',(34,-13.71,.061),(31.2,-14,-.8),159,3.6,cut.collection)
s22=variant('22   •   TEvap | detalhe das camadas',[far,C])
architectural(s22,'Camadas | aproximação',(36.72,-9.741,-.005),(31.15,-11.659,-.913),scale=4.958)
studio(s22,(31.162,-10.81,-.85),4.6)
# planta de contexto na cota de fundo
a18=variant('18   •   Implantação | redes enterradas',[full,tea,grey1])
siteC=col('MT 06   •   Referências | implantação',a18.collection)
box('Plano técnico | fundo',fundo,-53,83,-31,53,-4.31,-4.24)
def outline(x,X,y,Y,z=-2.01,r=.036,m=enam):
    pipe('Contorno de apoio',m,[(x,y,z),(X,y,z),(X,Y,z),(x,Y,z),(x,y,z)],r)
outline(-.15,11.85,-.15,17.35)
outline(21,36,-5,15)
outline(26.5,30.50,-7,-4)
outline(21.8,26.30,-15.45,-11.95)
outline(-10.87,-4.36,-.55,11.38)
outline(30,32.4,-18,-10)
g10=json.loads((src/'R10/geometria.json').read_text())
pipe('Lago | contorno',cold,[(x,y,-2.046) for x,y in (g10['lago']+[g10['lago'][0]])],.055)
for x,y,txt,sz in [(5.82,13.739,'CASA',.911),(28.5,-5.46,'GALINHEIRO',.477),(25,-16.87,'TILÁPIAS',.606),(27.868,4.25,'PIQUETES',.676),(-3.13,-4.24,'LAGO',.735),(-7.342,5.336,'HORTA',.673),(-12.79,18.863,'CB 1',.566),(16.475,17.715,'CB 2',.566),(31.14,-19.13,'TEvap',.791)]:tag(txt,x,y,-1.928,sz)
for j,(_,n0,x,y,z,cat) in enumerate(points):
    if cat=='n':tag(n0,x+(.86 if j<3 else 0),y+(-.736 if j<3 else -.858),-.009,.516,sleeve)
for code,cat,ps in [(k,l,m) for k,n0,l,m in routes if k in ('E','G','C','N')]:
    for p,q in zip(ps,ps[1:]):
        if math.dist(p[:2],q[:2])>2.2:
            v=(Vector(q)-Vector(p)).normalized();u=(Vector(q)+Vector(p))/2
            rod('Sentido • '+code,sew if cat=='n' else cin,u-v*.264,u+v*.264,.177,.012,k=16)
architectural(a18,'Rede | vista superior',(9.6,.20,54),(9.6,.19,0),scale=53.50)
a18.render.resolution_y=1512;studio(a18,(9,1,0),27)
# planta dos ramais. Os dois esquemas usam a mesma câmera.
s19=variant('19   •   Ramais | B + I',[full])
core=col('MT 07   •   Referências | ramais',s19.collection)
box('Plano técnico',fundo,-30,38,-25,31,-4.368,-4.29)
for b in [(-.15,11.85,-.15,17.35),(0,4.5,0,1.8),(7.1,11.7,7.90,10.05),(0,4.5,5.35,10.05),(4.65,6.95,0,3.40),(-3.85,-.15,-.95,10.2)]:outline(*b,z=-3.96,r=.016)
for x,y,txt in [(5.804,1.63,'ESCADA'),(2.33,7.48,'COZINHA'),(2.164,10.75,'TÉRREO'),(9.42,10.71,'SOCIAL'),(2.18,-.64,'SUÍTE  /  Q1'),(8.343,5.822,'LAVABO'),(-2.216,5.916,'GOURMET'),(13.715,9.513,'SAÍDAS'),(6.455,13.457,'ESPERA DO SUBSOLO')]:tag(txt,x,y,-3.786,.268,enam)
s23=variant('23   •   Ramais | A + D',[alt,core])
for ss in [s19,s23]:
    architectural(ss,'Ramais | planta',(5.29,11.63,29.81),(5.29,6.127,-.767),scale=21.211)
    ss.render.resolution_y=1460
    studio(ss,(5.812,6.72,-.781),11)
note('Cenas técnicas')

sc.name='01   •   Casa R11  |  38 vistas fixas'
sc['Estudo']='Casa de sítio • Bahia • R11'
sc['Banheiros']='B + I em uso. F17 e F36 • banheira para dois. 10 e 12 social A. 11 e 13 suíte D.'
sc['Manutenção']='15–16 • fundos, porta e patamar. 20–21 • acesso removível e corte. Estudo de viabilidade.'
sc['Esgoto']='17 e 22 • TEvap. 18 • rede geral. 19 • B + I. 23 • A + D. Traçados de estudo.'
for s in bpy.data.scenes:s.use_fake_user=True
bpy.context.window.scene=sc;sc.frame_set(36);sc.camera=next(m.camera for m in sc.timeline_markers if m.frame==36)
for screen in bpy.data.screens:
    for ar in screen.areas:
        if ar.type=='VIEW_3D':
            sp=ar.spaces.active;sp.use_local_camera=False;sp.camera=sc.camera;sp.clip_end=700
            sp.overlay.show_overlays=False;sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
            sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=6
bpy.context.view_layer.update()
for tx in bpy.data.texts:
    if 'LEIA-ME' in tx.name:
        old=tx.as_string().split('Consulte Abrir.')[0].replace('R10','R11')
        tx.clear();tx.name='LEIA-ME • R11'
        tx.write(old+"""15–16   Fundos, painel fechado e acesso à torre. Vegetação próxima omitida na 15.
17 e 22   Fossa de evapotranspiração em corte e detalhe da entrada.
18–19   Rede geral e ramais B + I. 23   Alternativa A + D.
20–21   Encaixe de manutenção e torre em corte.
01   Quadros 17 e 36. Banheira de casal 1,90 × 1,35 m e uma ducha. 11 e 13 preservam D.
Terracota • vasos → TEvap. Verde-azulado • águas cinzas → círculos de bananeiras.
Violeta • ventilação em estudo. Âmbar • espera técnica do subsolo.
Coleções HS excluídas nas vistas comuns. Selecione a cena 18 ou 19 para ver os tubos.
Estudo preliminar. Conferir estrutura, trabalho em altura, esgoto e distâncias antes da obra.
Consulte Abrir-R11.html e Projeto-R11.md na pasta desta revisão.

PASSEIO  /  INÍCIO E FIM DE CADA TRECHO
"""+'\n'.join('%4d – %4d   %s'%tuple(row) for row in g10['passeio']))
g10['cenas']={s.name[:2]:s.name.split('•')[-1].strip() for s in bpy.data.scenes}
g10['fotos']={str(t.frame):t.camera.name.split('•')[-1].strip() for t in sc.timeline_markers if t.camera}
assert len(g10['cenas'])==23 and len(g10['fotos'])==38
(out/'Fontes/geometria.json').write_text(json.dumps(g10,indent=2,ensure_ascii=False))
assert not bpy.utils.blend_paths()
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Casa-Sitio-R11.blend'),compress=True)
print('SALVO R11',len(sc.objects),len(bpy.data.scenes),flush=True)

def render10(todo,final=False):
    dest=out/'Perspectivas' if final else W/'check'
    pref=bpy.context.preferences.addons['cycles'].preferences
    pref.compute_device_type='METAL';pref.refresh_devices()
    for d in pref.devices:d.use=d.type=='METAL'
    for n in todo:
        s=sc if n<100 else scene(n-100)
        bpy.context.window.scene=s;s.frame_set(n if n<100 else 1)
        s.cycles.device='GPU';s.cycles.samples=17 if final else 5
        s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2
        s.render.use_persistent_data=s==sc
        s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96 if final else 90
        s.render.resolution_percentage=100 if final else 30
        key='F%02d'%n if n<100 else 'S%02d'%(n-100)
        s.render.filepath=str(dest/(key+'.jpg'))
        print('FOTO',key,s.camera.name,flush=True)
        bpy.ops.render.render(scene=s.name,write_still=True)
    print('Pronto',flush=True)
if '--fotos' in sys.argv:render10(list(range(1,39))+[100+i for i in range(2,24) if i!=8],True)
