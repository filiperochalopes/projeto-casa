"""Casa de sítio • R12. Usa a cópia R11, em segundo plano, sem alterar o original."""
import bpy, math,random,sys,json,time
from math import *
from mathutils import Vector,Matrix
from pathlib import Path
assert bpy.app.background and bpy.data.filepath.endswith('/Casa-Sitio-R11.blend') and len(bpy.data.scenes)==23
src=Path(bpy.data.filepath).resolve().parent/'Fontes'
W=Path(__file__).resolve().parent
out=W/'ativo' if W.name=='12' else W.parent/'Recriacao12'
assert W.name=='12' or not (out/'Casa-Sitio.blend').exists()
for folder in ('Perspectivas','Fontes'):(out/folder).mkdir(exist_ok=True,parents=True)
t0=time.time();random.seed(721)
U=random.uniform;pick=random.choice
sc=next(s for s in bpy.data.scenes if s.name.startswith('01 '));bpy.context.window.scene=sc
B,T,M,R,L,I,FX,LL,HS=list(sc.collection.children)
base=(src/'Base/casa.py').read_text().splitlines();defs=(src/'revisao.py').read_text().splitlines()
for a,b in [(16,40),(43,64)]:exec('\n'.join(defs[a-1:b]),globals())
def group(n):return next(g for g in bpy.data.collections if g.name.startswith(n+' '))
def link(g,o):
    if not g.objects.get(o.name):g.objects.link(o)
def replace(p,g,h):
    p.children.unlink(g);p.children.link(h)
def mv(o,p,q,a):
    rot=Matrix.Rotation(a,3,'Z')
    o.location=V(q)+rot@(o.location-V(p));o.rotation_euler=(rot@o.rotation_euler.to_matrix()).to_euler()
def ref(s,tgt,rad=7.4):
    s.world=scene(3).world
    for name,v,en,color in [('céu',(.45,-.68,1.31),46,(1,.91,.78)),('difusor',(-1.12,.32,.79),24,(.76,.85,1))]:
        lightAt('Estudo | '+name,Vector(tgt)+Vector(v)*rad,tgt,en*rad*rad,.82*rad,s.collection,color=color)
    s.view_settings.exposure=-.32
plaster=material('21  Reboco | pintura branca fosca','f6f6f3',.79,0,('ffffff',3.8,.00062,93))
lac=material('21  Interior dos nichos | branco acetinado','f6f6f4',.37,0,('ffffff',4.3,.00011,124))
whitefloor=material('21  Piso de closet | branco mineral','e5e5df',.48,0,('f4f4ef',5,.0009,118))
argent=mt['17  Espelho de prata'];fita=next(x for x in mt if 'Fita | led difuso' in x.name)
zM=2.95;H=roof();tour=scene(8)
# Retirar somente a verga alternativa de entrada
viga=group('09')
s9=scene(9)
assert 'Verga' in viga.name
bpy.data.scenes.remove(s9,do_unlink=True)
for ob in list(viga.objects):
    if len(ob.users_collection)==1:drop(ob)
bpy.data.collections.remove(viga,do_unlink=True)
# C no térreo compartilhado. Guardar os acessos íntegros de B e A.
TA=group('02A');TB=duplicate(T,'02B   /   Térreo | social único')
T.children.unlink(child(T,'T 14'))
oldwall=coll('AB   •   Parede Q3 fechada',TA);TB.children.link(oldwall)
for o in list(child(T,'T 03').objects):
    if o.name.startswith('Q3 • banhos'):moved(o,oldwall)
assert len(oldwall.objects)==2
T.name='02   /   Térreo C   |   social + suíte 3'
# A antiga mesa impedia a porta de correr. Reorientada sob a janela.
C=child(T,'T 06')
for o in list(C.objects):
    if o.location.x>8 and o.location.y<-6.6:
        drop(o)
    elif o.name.startswith('Colchão') and abs(o.location.y+5)<.004:
        o.name='Q3 • colchão de solteiro 90 × 190'
runpiece(562,577)
tab(11.40,6.594,0,.503,1.55,.742);chair(10.97,6.607,0,-1,0)
box('Q3 • caderno',sage,11.249,11.527,6.28,6.476,.744,.77,.009)
ln('Q3 • lápis',brass,(11.243,6.276,.781),(11.412,6.468,.781),.005)
# Reboco das quatro faces e pintura das prateleiras e frentes internas.
for g in (group('T 12'),group('M 08'),group('T 13')):
    for o in list(g.objects):
        if o.name.startswith('Rouparia') or not o.active_material:continue
        nm=o.active_material.name
        if nm.startswith('15  Alvenaria') or o.name.startswith(('Despensa | pilarete','Despensa | prateleira')):o.active_material=plaster
        if nm.startswith('15  Carvalho mel') or ('folha recolhida' in o.name or 'porta recolhida' in o.name):o.active_material=lac
for o in group('T 04').objects:
    if o.name.startswith('Cozinha e despensa') and abs(o.location.y+5.357)<.004:o.active_material=plaster
for o in group('M 02').objects:
    if o.name.startswith(('Banho • closet | folha','Closet • quarto | folha')):o.active_material=lac
def coat(n,D,t,a,b,z,Z,gaps=()):
    for u,v,lo,hi in parts(a,b,z,Z,gaps):strip(n+' | reboco branco',plaster,D,t,u,v,lo,hi,.012)
def whiten(n,x,X,y,Y,z,Z):
    box(n+' | piso mineral',whitefloor,x,X,y,Y,z+.0003,z+.003)
    box(n+' | forro branco',plaster,x,X,y,Y,Z-.022,Z)
C=group('T 12')
whiten('Q1',2.55,4.50,0,1.80,0,2.67)
coat('Q1','X',.006,2.55,4.5,0,2.75,[(2.9,4.1,1.42,2.27)])
coat('Q1','X',1.794,2.55,4.5,0,2.75,[(2.75,4.30,0,2.15)])
for x in (2.556,4.494):coat('Q1','Y',x,0,1.8,0,2.75)
for j,(ya,yb,a,b) in enumerate([(0,3.19,2.15,3.07),(5.62,7.75,5.754,6.674)],2):
    n='Q%d'%j
    whiten(n,7.1,8.58,ya,yb,0,2.673)
    coat(n,'Y',7.106,ya,yb,0,2.75);coat(n,'Y',8.574,ya,yb,0,2.75,[(a,b,0,2.15)])
    for y in (ya+.006,yb-.006):coat(n,'X',y,7.10,8.58,0,2.75)
    cb(n+' • linha do forro',fita,8.123,(ya+yb)/2,2.648,.054,yb-ya-.49,.009,.004)
C=group('M 08')
whiten('Master',0,4.50,3.75,6,zM,5.83)
for x in (.006,4.494):coat('Master','Y',x,3.75,6,zM,H)
for y,a,b in [(3.756,3.60,4.4),(5.994,3.65,4.45)]:coat('Master','X',y,0,4.50,zM,H,[(a,b,zM,zM+2.15)])
cb('Master • linha central',fita,2.16,4.875,5.805,3.58,.045,.009,.003)
# Face direita ao chegar do quarto, paralela à divisória da galeria
cb('Corpo inteiro • moldura em latão',brass,4.461,4.878,4.08,.042,1.096,2.096,.016)
cb('Corpo inteiro • espelho de prata',argent,4.434,4.878,4.08,.016,1.05,2.05,.006)
for y in (4.299,5.457):cb('Corpo inteiro • luz vertical',fita,4.473,y,4.086,.022,.018,1.926,.008)
# Galeria. Transformar também os pés, todas as teclas e o banco
C=group('M 06');ns=nk=0
for o in list(C.objects):
    if -o.location.y<7.75:continue
    if o.location.x>9.26:
        mv(o,(10.41,8.41,2.95),(11.184,8.854,2.95),-pi/2);ns+=1
    elif o.name.startswith(('Violão','Boca')):
        mv(o,(8.94,9.359,2.95),(9.092,7.892,2.95),pi)
    else:
        mv(o,(7.85,9.35,2.95),(7.994,8.032,2.95),pi);nk+=1
assert ns==10 and nk>=90,(ns,nk)
for x in (7.33,8.664):cb('Piano • lateral',frame,x,8.104,3.704,.048,.263,.065,.006)
cb('Piano • console',frame,7.994,7.951,3.715,1.458,.071,.099,.009)
for i in range(9):cb('Piano • seletor',brass,7.414+i*.033,7.978,3.769,.018,.02,.008)
cb('Piano • estante',oak,7.994,7.878,3.89,.678,.026,.338,.01).rotation_euler.x=-.19
box('Piano • apoio',oak,7.64,8.35,7.869,7.982,3.743,3.765,.005)
box('Piano • pedal',steel,7.89,8.12,7.961,8.151,2.95,2.982,.009)
for i in range(3):cb('Piano • pedaleira',brass,7.943+i*.059,8.166,2.989,.044,.139,.017,.005)
cb('Galeria • tapete',sage,9.67,9.349,2.958,1.84,.858,.012,.005)
lamp('Galeria • música',8.236,8.801,5.159,112,1.812,(1,.905,.819))
lamp('Galeria • leitura',10.719,9.2,5.255,79,1.91,(1,.904,.82))

# Compartimentos independentes com portas de correr abertas
C=col('T 15   •   C | Social 1 e banho privativo do Q3',T);t15=C
ab1=[(8.32,9.19,0,2.19)];ab2=[(9.57,10.49,0,2.19)]
wall('Q3 | porta do banho privativo','X',7.825,7.1,11.7,0,2.75,ab2)
wall('Social 1 | única entrada pelo salão','X',10.125,6.95,11.70,0,2.95,ab1)
wall('Social 1 | separação do banho 3','Y',9.375,7.90,10.05,0,2.75)
room('Social 1',7.10,9.30,7.90,10.05,0,2.75,dict(n=ab1))
room('Suíte 3',9.45,11.70,7.90,10.05,0,2.75,dict(s=ab2,w=[(8.40,9.40,1.56,2.30)]))
def slideX(n,y,l,r,s):
    for x in (l+.014,r-.014):cb(n+' | marco',frame,x,y,1.091,.028,.161,2.176,.003)
    cb(n+' | travessa',frame,(l+r)/2,y,2.169,r-l,.164,.041,.005)
    ln0=r-l+.046
    x=r+ln0/2 if s<0 else l-ln0/2
    cb(n+' | trilho',steel,l if s>0 else r,y+s*.126,2.215,ln0*2+.08,.085,.095,.006)
    cb(n+' | folha de correr aberta',wood,x,y+s*.122,1.09,ln0,.046,2.163,.007)
    for k in (-1,1):cb(n+' | puxador embutido',brass,x+s*(ln0/2-.092),y+s*.122+k*.024,1.047,.039,.005,.236,.002)
slideX('Q3 • banho privativo',7.825,9.57,10.49,-1)
slideX('Social 1 • salão',10.125,8.32,9.19,1)
toilet(8.75,7.924,0)
antes=set(C.objects)
toilet(10.05,7.924,0)
for o in set(C.objects)-antes:mv(o,(10.05,7.924,0),(10.05,10.022,0),pi)
for x,y,dir0 in [(7.41,9.42,1),(11.385,9.42,-1)]:
    vanity(x,y,0)
    # espelhos e torneiras de parede
    for o in list(C.objects):
        if o.name.startswith(('Torneira','Bica')) and abs(o.location.x-x)<.04:mv(o,(x,y,0),(x,y,0),-pi/2*dir0)
    v=7.132 if dir0==1 else 11.668
    cb('Banhos | espelho',argent,v,y,1.525,.026,.611,1.072,.008)
    cb('Banhos | arandela',fita,v+.039*dir0,y,2.098,.061,.632,.042,.006)
    cb('Banhos | bancada mineral',whitefloor,x,y,.803,.544,.578,.064,.014)
    y0=8.41;x0=7.18 if dir0==1 else 11.62
    shower(x0,y0,0,dir0)
    xg=x0+dir0*.858
    cb('Banhos | painel fixo',clear,xg,8.398,1.067,.011,.952,2.12)
    for yi in [7.934,8.87]:cyl('Banhos | perfil de vidro',inox,xg,yi,.012,2.09,.012)
    cb('Banhos | piso do box',wet,x0+dir0*.399,8.398,.007,.912,.956,.005)
    cb('Banhos | ralo',inox,x0+dir0*.58,8.407,.011,.073,.602,.007)
    ln('Banhos | barra',brass,(x0+dir0*.079,7.962,1.238),(x0+dir0*.571,7.962,1.238),.011)
    cb('Banhos | toalha',linen,x0+dir0*.374,7.988,1.006,.309,.041,.475,.015)
    cb('Banhos | faixa da toalha',sage,x0+dir0*.374,8.011,.866,.307,.005,.035,.002)
    cb('Banhos | suporte',brass,x+dir0*.24,9.623,.849,.054,.058,.054,.004)
for x in (8.34,10.54):
    cyl('Banhos | luminária',light,x,8.892,2.487,.022,.084)
    lightAt('C • banho',(x,8.892,2.455),(x,8.892,0),49,.885,C,color=(1,.937,.862))
# Exaustão. Os dutos são reservas a compatibilizar com a estrutura
def fan(n,x,y,z):
    cb(n+' • aro',lac,x,y,z-.012,.318,.318,.027,.009)
    cb(n+' • sombra',dark,x,y,z-.028,.273,.273,.011,.005)
    for j in range(15):cb(n+' • lâmina',lac,x,y-.119+j*.017,z-.037,.274,.009,.018,.002)
    for i in [-1,1]:
        for k in [-1,1]:cyl(n+' • parafuso',inox,x+i*.146,y+k*.146,z-.028,.006,.004)
    cyl(n+' • motor',steel,x,y,z+.011,.109,.109)
C=col('EX 01   •   Exaustão exclusiva | Social 1',T)
TA.children.link(C)
box('EX1 | faixa de forro',plaster,7.119,9.281,9.458,10.03,2.352,2.38)
box('EX1 | retorno',plaster,7.119,9.281,9.458,9.476,2.354,2.745)
box('EX1 | sanca de passagem',plaster,9.468,11.681,9.459,10.032,2.352,2.38)
box('EX1 | retorno de passagem',plaster,9.468,11.681,9.458,9.476,2.354,2.745)
fan('EX1',8.584,9.7,2.352)
pipe('EX1 | passagem acima do forro',inox,[(8.584,9.70,2.436),(8.584,9.70,2.516),(11.909,9.70,2.516)],.072)
cb('EX1 | descarga a oeste',frame,11.873,9.70,2.516,.062,.271,.249,.008)
for i in range(7):cb('EX1 | aleta externa',inox,11.914,9.7,2.423+i*.031,.042,.248,.011,.003).rotation_euler.y=.44
C=group('M 04')
box('EX2 | forro do sanitário',plaster,3.352,4.483,.017,1.595,5.354,5.386)
fan('EX2',3.926,.725,5.354)
pipe('EX2 | saída exclusiva do vaso',inox,[(3.926,.725,5.423),(3.926,.725,5.864),(3.926,-.195,5.864)],.07)
cb('EX2 | descarga acima da janela',frame,3.926,-.177,5.864,.285,.073,.259,.008)
for i in range(7):cb('EX2 | aleta externa',inox,3.926,-.222,5.77+i*.031,.257,.045,.011,.002).rotation_euler.x=-.44
lamp('Sanitário da suíte | luz',3.928,1.215,5.24,41,.586,(1,.932,.81))
# Abertura real no nicho, com a porta privativa de abrir preservada
for o in list(C.objects):
    if o.name.startswith('Nicho sanitário • porta | trilho'):drop(o)
    elif o.name.startswith(('Nicho sanitário • porta | folha','Nicho sanitário • porta | puxador')):
        mv(o,(3.542,1.652,2.95),(3.542,1.761,2.95),-pi*.49)
for z in (3.148,4.002,4.875):cyl('Sanitário | dobradiça',brass,3.54,1.759,z,.107,.013)
# Câmera de inspeção do vão central em U
ss=variant('09   •   Escada interna | três níveis',[])
C=col('ESC   •   Escada interna em corte',ss.collection)
for k in ('T 01','S 02'):
    for o in group(k).objects:
        if o.name.startswith(('Degrau • U','Espelho • U','Longarina','Balaústre','Corrimão | U','Patamar • 1,10')):link(C,o)
assert sum(o.name.startswith('Degrau • U') for o in C.objects)==34
for v,n in [(-2.95,'Subsolo'),(0,'Térreo'),(2.95,'Mezanino')]:
    box('ESC | '+n,pol,4.65,6.95,3.40,4.462,v-.176,v,.005)
    box('ESC | borda '+n,brass,4.65,6.95,4.462,4.478,v-.148,v-.128,.001)
box('ESC | chão',whitefloor,-9,22,-12,22,-3.245,-3.199)
ss.camera=camera('Corte • escada interna',(13.765,9.12,4.83),(5.8,2.132,.186),ss.collection,scale=13.2)
ss.render.resolution_x=1440;ss.render.resolution_y=1700;ss.camera.data.ortho_scale=8.719
ref(ss,(5.8,1.87,0),6.64)
for zz in (0,-2.95):
    lamp('Escada • patamar',5.851,.72,zz+4.034,54,1.374,(1,.866,.731))
note('Banhos e escadas')

exec('\n'.join(defs[289:299]),globals())
sc.frame_end=46
fcam(28,'Social 1 | uso comum',(9.12,9.864,1.495),(7.91,8.368,1.277),13.9,.032)
fcam(29,'Suíte 3 | banho privativo',(9.696,8.095,1.487),(10.957,9.48,1.134),14.2,.034)
fcam(39,'Suíte 3 | cama de solteiro e mesa',(8.782,7.455,1.64),(10.48,5.593,1.014),15.6,.03)
fcam(40,'Galeria | sofá e teclado',(6.414,9.71,4.519),(9.063,8.361,4.112),16.9,.045)
fcam(41,'Escada | térreo e mezanino',(5.272,5.219,1.55),(5.732,1.21,1.551),17,.073)
fcam(42,'Closet | espelho de corpo inteiro',(2.312,4.536,4.233),(4.441,4.866,4.115),16.8,.0)
fcam(43,'Suíte | vaso e exaustão',(3.966,2.92,4.354),(3.921,.716,4.378),14.04,.014)
fcam(44,'Suíte | bancada de duas cubas',(2.985,1.585,4.561),(1.619,3.319,4.073),15.2,.014)
fcam(45,'Suíte 3 | porta para o banho',(9.98,4.624,1.55),(9.996,7.989,1.247),20.4,.017)
fcam(46,'Social 1 | grelha de exaustão e saída',(8.233,8.083,1.405),(8.50,9.674,1.913),17,.026)
FX.name='07   /   Câmeras fixas   |   1 a 46'
sc.frame_set(40);sc.camera=cams[40]
note('Novas câmeras')


net=json.loads((src/'redes.json').read_text())
HF=bpy.data.collections.new('HS F   •   C | Social 1 e suíte 3')
C=HF
for ob in group('HS A').objects:
    if 'ramal direito' not in ob.name:
        o=ob.copy();o.name=ob.name.replace('A •','C •');o['Rede']='F';HF.objects.link(o)
po=[(10.05,9.629,.107),(10.05,9.629,-.532),(10.05,8.317,-.595)]
pipe('C • ramal privativo Q3',mt['20  Esgoto sanitário | vasos'],po,.055)['Rede']='F'
for p in po[1:]:orb('Joelho • C • suíte 3',mt['20  Uniões | esgoto'],*p,.062,.062,.062,k=12)
net['routes']+=[['F',n0.replace('A •','C •').replace('ramal direito','ramal privativo Q3'),cat,po if 'ramal direito' in n0 else pts] for key,n0,cat,pts in net['routes'] if key=='A']
net['exaustao']={'EX1':[[8.584,9.7,2.352],[8.584,9.7,2.516],[11.909,9.7,2.516]],'EX2':[[3.926,.725,5.354],[3.926,.725,5.864],[3.926,-.195,5.864]]}
(out/'Fontes/redes.json').write_text(json.dumps(net,ensure_ascii=False,indent=2))
for key,lab in [('HS 00','principal C + I'),('HS 03','C + D')]:
    g=group(key);replace(g,group('HS B'),HF);g.name=key+'   /   Redes | '+lab
hb=duplicate(group('HS 02'),'HS 04   /   Redes | B + I');replace(hb,group('HS A'),group('HS B'))
s24=variant('24   •   B | social único',[B,TB,M,R,L,I,LL,hb])
s24.camera=camera('B • acesso',(7.199,9.818,1.509),(9.253,8.375,1.091),s24.collection,15.4,shift=.012)
bpy.context.window.scene=s24;bpy.context.view_layer.update()
bpy.context.view_layer.layer_collection.children[hb.name].exclude=True
s25=scene(3).copy();s25.name='25   •   Térreo B | planta';replace(s25.collection,T,TB)
s26=scene(19).copy();s26.name='26   •   Ramais | B + I';replace(s26.collection,HS,hb)
scene(19).name='19   •   Ramais | C + I'
scene(3).name='03   •   Térreo C | social e suíte 3'
scene(4).name='04   •   Mezanino I | banho de casal'
for g0 in (group('MT 07'),):
    for ob in g0.objects:
        if ob.type=='FONT' and ob.data.body=='SOCIAL':ob.data.body='BANHOS'
# Retirar forros apenas das vistas seccionadas
teto=bpy.data.collections.new('FT   /   Forros | closets')
wc=bpy.data.collections.new('FE   /   Exaustão privativa I')
for g in (group('T 12'),group('M 08'),group('M 04')):
    for o in list(g.objects):
        if 'forro branco' in o.name or 'linha do forro' in o.name or 'linha central' in o.name:moved(o,teto)
        if o.name.startswith('EX2'):moved(o,wc)
ex1=group('EX 01')
for s0 in [sc,tour,scene(7),scene(10),scene(11),scene(15),scene(16),s24]:
    s0.collection.children.link(teto)
    s0.collection.children.link(wc)
for s0 in (scene(3),scene(12)):
    bpy.context.window.scene=s0;bpy.context.view_layer.update()
    for x in bpy.context.view_layer.layer_collection.children:
        if x.children.get(ex1.name):x.children[ex1.name].exclude=True
lance=bpy.data.collections.new('ESC 2   /   Chegada ao mezanino')
for o in group('T 01').objects:
    if o.name.startswith(('Degrau • U','Espelho • U','Longarina','Balaústre','Corrimão | U','Patamar • 1,10')):link(lance,o)
for s0 in (scene(4),scene(13)):s0.collection.children.link(lance)
for o in list(tour.objects):
    if o.type=='CAMERA':drop(o)
for mk in list(tour.timeline_markers):tour.timeline_markers.remove(mk)
wdir=src/'Base'
exec('\n'.join(defs[392:400]),globals())
shots[23]=('Social 1',(9.12,9.864,1.495),(8.74,9.548,1.51),(7.91,8.368,1.277),13.9,(7.449,8.845,1.244),.032)
take('Suíte 3 | quarto',(8.791,7.455,1.64),(9.417,7.214,1.566),(10.48,5.593,1.014),15.6,(11.18,6.128,1.013),.03)
take('Suíte 3 | banho',(9.963,7.517,1.496),(9.84,8.657,1.473),(10.714,9.55,1.176),15,(11.3,9.295,1.21),.034)
take('Escada interna',(5.28,5.219,1.56),(5.28,3.395,1.685),(5.732,1.21,1.551),17,(5.28,.754,2.452),.073)
take('Mezanino | música',(6.414,9.71,4.519),(8.448,9.543,4.493),(9.063,8.361,4.112),16.9,(10.89,8.65,4.107),.045)
take('Closet | espelho',(1.557,4.745,4.419),(3.066,4.867,4.251),(4.441,4.866,4.115),16.8,(4.431,4.78,4.059),0)
exec('\n'.join(defs[400:423]).replace('12,13,14,15,16,25','12,29,13,30,31,32,14,15,33,16,25'),globals())
print(toc,flush=True)


sc.name='01   •   Casa R12  |  46 vistas fixas'
sc['Estudo']='Casa de sítio • Bahia • R12'
sc['Visita']='08 • câmera única • 30 trechos'
sc['Banheiros']='C + I em uso. F28 Social 1, F29 suíte 3. F17, F36 e F43–44 suíte master. Alternativas A 10/12, B 24/25 e D 11/13.'
sc['Esgoto']='17 e 22 • TEvap. 18 • rede geral. 19 • C + I. 23 • A + D. 26 • B + I. Traçados de estudo.'
geo=json.loads((src/'geometria.json').read_text())
geo.update(passeio=toc,cenas={s.name[:2]:s.name.split('•')[-1].strip() for s in bpy.data.scenes},fotos={str(t.frame):t.camera.name.split('•')[-1].strip() for t in sc.timeline_markers})
assert len(toc)==30 and len(geo['fotos'])==46
(out/'Fontes/geometria.json').write_text(json.dumps(geo,ensure_ascii=False,indent=2))
for s in bpy.data.scenes:s.use_fake_user=True
bpy.context.window.scene=sc;sc.frame_set(40);sc.camera=cams[40]
for screen in bpy.data.screens:
    for ar in screen.areas:
        if ar.type=='VIEW_3D':
            sp=ar.spaces.active;sp.use_local_camera=False;sp.camera=sc.camera;sp.clip_end=700
            sp.overlay.show_overlays=False;sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
            sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=6
bpy.context.view_layer.update()
for tx in bpy.data.texts:
    if 'LEIA-ME' in tx.name:
        tx.clear();tx.name='LEIA-ME • R12'
        tx.write('CASA DE SÍTIO     /     R12     •     Estudo preliminar em metros\n\n')
        tx.write('Use o seletor de cenas. Na 01, digite o quadro da vista e use o 0 numérico para olhar pela câmera.\nA cena 08 é um passeio para a prévia no Blender. Use a barra de espaço. Não há vídeo exportado.\n')
        tx.write('Closets e despensa em reboco branco. Espelho de corpo inteiro no closet master à direita da entrada do quarto.\n')
        tx.write('Entrada com dois pilares de pedra e duas lanternas. Sem travessa superior.\n'+sc['Banheiros']+'\n'+sc['Esgoto']+'\n')
        tx.write('O acesso técnico, a estrutura e as instalações requerem projetos executivos. Consulte Abrir.html e Projeto.md.\n\n')
        for k,v in sorted(geo['cenas'].items()):tx.write(k+'     '+v+'\n')
        for k,v in sorted(geo['fotos'].items(),key=lambda x:int(x[0])):tx.write('F%02d    '%int(k)+v+'\n')
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Casa-Sitio.blend'),compress=True)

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
if '--fotos' in sys.argv:render10(list(range(1,47))+[100+i for i in range(2,27) if i!=8],True)
