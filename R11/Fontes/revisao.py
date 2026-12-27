import bpy,os,math,sys,random,time,re
from math import *
from pathlib import Path
from mathutils import Vector, Matrix
from collections import defaultdict
src=Path(__file__).resolve().parent
root=src.parent/'Recriacao'
wdir=src/'Base'; out=root; rev=wdir
t0=time.time(); random.seed(4223)
U=random.uniform;pick=random.choice
sc=bpy.context.scene
assert bpy.app.background and bpy.data.filepath.endswith("Casa-Sitio-v9.blend") and len(sc.timeline_markers)==27
B,T,M,R,L,I,FX,LL=list(sc.collection.children)
zB=-2.95;zM=2.95
base=(wdir/'casa.py').read_text().splitlines()
def runpiece(x,y):
    exec('\n'.join(base[x-1:y]),globals())
runpiece(14,16);runpiece(23,53)
mt=bpy.data.materials
names=['joint','steel','frame','dark','silver','inox','brass','con','stone','pol','anti','micro','wet','clear','solar','mirror','water','milk','pv','grid','absorb','wood','oak','deck','linen','white','sage','ochre','slate','cer','gran','light','off','red','cold','grass','soil','gravel','bark']
for k in names:
    n=next(i.split("'")[1] for i in base if i.startswith(k+'='))
    globals()[k]=mt[n]
bricks=[m for m in mt if m.name.startswith('01  Solo')]
leaves=[m for m in mt if m.name.startswith('10  Folha')]
rocks=[m for m in mt if m.name.startswith('10  Seixo')]
runpiece(110,160);runpiece(168,228);runpiece(241,254);runpiece(283,287);runpiece(896,910);runpiece(1067,1072);runpiece(1076,1080)
def drop(o):bpy.data.objects.remove(o,do_unlink=True)
def allnamed(pre):return [o for o in sc.objects if o.name.startswith(pre)]
def lamp(n,x,y,z,W,d,color=(1,.8,.60)):
    return lightAt(n,(x,y,z),(x,y,z-1),W,d,I,color=color)
def bar(n,m,P,Q,w,h,b=.003):
    a=Vector(P); d=Vector(Q)-a; s=a+d*.5; s0=cb(n,m,*s,d.length,w,h,b)
    s0.rotation_euler=V(d).to_track_quat('X','Z').to_euler()
    return s0
def pipe(n,m,pts,r=.01):
    cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.resolution_u=1;cu.bevel_depth=r;cu.bevel_resolution=2;cu.use_fill_caps=True
    sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
    sp.points.foreach_set('co',[c for v in pts for c in (*V(v),1)])
    cu.materials.append(m);return obj(n,cu)
import json
W=src;out=out/'R10';assert not (out/'Casa-Sitio-R10.blend').exists(), 'Mova a recriação anterior';(out/'Fontes').mkdir(exist_ok=True,parents=True);(out/'Perspectivas').mkdir(exist_ok=True);params=json.loads((W/'R10.json').read_text())
runpiece(229,240);runpiece(255,282);runpiece(627,645)
def scene(i):return next(s for s in bpy.data.scenes if s.name.startswith('%02d '%i))
def child(g,n):return next(s for s in g.children if s.name.startswith(n+' '))
def moved(o,where):
    for x in list(o.users_collection):x.objects.unlink(o)
    where.objects.link(o)
def duplicate(base,n):
    other=bpy.data.collections.new(n)
    for c in base.children:other.children.link(c)
    for o in base.objects:other.objects.link(o)
    return other
def configure(s):
    s.unit_settings.system='METRIC';s.unit_settings.length_unit='METERS'
    s.world=sc.world;s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=True;s.cycles.transparent_max_bounces=16;s.cycles.max_bounces=6
    s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=-.12
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.fps=24
    s.render.filepath='//Render/'+s.name[:2]+'-';s.frame_start=1;s.frame_end=1
def variant(txt,layers):
    s=bpy.data.scenes.new(txt);configure(s)
    for g in layers:s.collection.children.link(g)
    return s
# Retirar os antigos cortes automáticos e a animação das folhas
sc.frame_set(1);tour=scene(8)
for o in list(tour.objects):
    if o.type=='CAMERA':drop(o)
for o in allnamed('Eixo do portão'):
    o.animation_data_clear();o.rotation_euler.z=0
for mk in list(tour.timeline_markers):tour.timeline_markers.remove(mk)
for a in list(bpy.data.actions):
    if not a.users:bpy.data.actions.remove(a)
tour.name='08   •   Passeio manual  |  câmera única'
# Banheiros alternativos independentes, todo o restante vinculado
TA=duplicate(T,'02A   /   Térreo  |  dois sociais')
MD=duplicate(M,'03D   /   Mezanino  |  duas duchas')
ca=coll('A 01   •   Social dividido',TA)
for g in (child(T,'T 04'),child(T,'T 07')):
    for o in list(g.objects):
        if o.name.startswith(('Social •','Sociais •')) or (g.name.startswith('T 07') and o.location.x>6.95):moved(o,ca)
child(T,'T 04').name='T 04   •   Revestimentos comuns'
cd=coll('D 01   •   Conjunto de duas duchas',MD)
for g in (child(M,'M 04'),child(M,'M 05'),child(M,'M 07')):
    for o in list(g.objects):
        if (g.name.startswith('M 04') and o.name.startswith(('Banho • perfil','Banho • vidro','Ralo linear','Fenda • ralo'))) or (g.name.startswith('M 05') and o.name.startswith(('Ducha •','Misturador'))) or (g.name.startswith('M 07') and not o.name.startswith('Toalha')):moved(o,cd)
col('T 14   •   B | social único com duas cubas',T)
soc=params['social'];l,r=soc['porta']
# vão livre de 90 cm, correr pelo salão
sn=[(l-.025,r+.025,0,2.18)]
wall('Social único • acesso','X',10.125,6.95,11.70,0,2.95,sn)
room('Social B',*soc['perimetro'],0,2.75,dict(n=sn,w=[(8.4,9.4,1.56,2.30)]))
for x in (l-.0125,r+.0125):cb('Batente do social',frame,x,10.125,1.09,.025,.164,2.18,.002)
cb('Trilho do social',steel,8.272,10.241,2.203,2.103,.083,.069,.005)
cb('Folha recolhida | salão',wood,8.738,10.252,1.1,.998,.047,2.184,.008)
for y in [10.218,10.286]:cb('Puxador embutido',brass,8.322,y,1.014,.045,.016,.281,.004)
toilet(*soc['vaso'],0)
# bancada suspensa, espelho e torneiras junto à parede
x,X,y,Y=soc['bancada']
box('Bancada suspensa • duas cubas',micro,x,X,y,Y,.756,.818,.02)
reflex=material('17  Espelho de prata','dddeda',.052,.987)
cb('Espelho | social',reflex,7.97,7.949,1.59,1.609,.026,.944,.012)
for a in (7.55,8.39):
    orb('Cuba de apoio | social',cer,a,8.218,.828,.207,.156,.089)
    orb('Cuba | cavidade',micro,a,8.219,.899,.166,.116,.03)
    cyl('Misturador de mesa',inox,a,8.005,.81,.265,.016)
    ln('Bica de mesa',inox,(a,8.005,1.075),(a,8.19,1.075),.016)
    cyl('Apoio sob bancada',inox,a,8.159,.38,.379,.033)
    ln('Sifão',inox,(a,8.159,.4),(a,7.925,.4),.034)
    cb('Toalha dobrada',linen,a,8.402,.845,.204,.068,.052,.015)
cb('Iluminação de espelho',light,7.973,7.984,2.102,1.625,.046,.034,.007)
for x0 in (9.05,):
    ln('Barra lateral rebatível',inox,(x0,7.996,.765),(x0,8.787,.765),.019)
    ln('Barra lateral rebatível',inox,(x0,7.996,.60),(x0,8.787,.60),.019)
    cyl('Fecho arredondado',inox,x0,8.787,.60,.165,.018)
    cb('Fixação da barra',inox,x0,7.95,.679,.105,.067,.31,.015)
ln('Barra de apoio',inox,(9.319,8.011,.932),(10.12,8.011,.932),.02)
for x0 in (9.32,10.12):ln('Chumbador',inox,(x0,7.918,.932),(x0,8.011,.932),.02)
box('Box | piso antiderrapante',wet,*soc['box'],.003,.006)
cb('Ralo | grelha',inox,11.06,8.046,.009,1.119,.067,.009,.004)
cb('Box | painel fixo',clear,10.404,8.436,1.048,.014,1.015,2.081)
cb('Box | perfil',inox,10.404,8.436,.017,.023,1.015,.023)
for i in range(6):cb('Banco de banho | cumaru',deck,11.458,8.535+i*.001,.464+.0,.377,.133,.044,.008).location.y=-(8.097+i*.181)
for y0 in (8.147,8.932):bar('Banco • apoio',inox,(11.641,y0,.123),(11.319,y0,.446),.033,.033)
cyl('Coluna | ducha social',inox,10.937,7.991,.901,1.32,.021)
ln('Braço | ducha social',inox,(10.937,7.991,2.221),(10.937,8.47,2.221),.021)
cyl('Ducha social',inox,10.937,8.47,2.164,.057,.137)
cyl('Comando de banho',steel,10.937,7.991,.92,.095,.047)
lamp('Luz | social B',9.011,9.126,2.441,139,2.4,(1,.905,.789))
lamp('Luz | box',10.956,8.59,2.427,43,1.07,(1,.918,.843))
# Banheira autoportante com espessura de borda e cavidade real
col('M 10   •   I | banho de imersão e ducha',M)
tub=params['suite']['banheira'];xx=(tub[0]+tub[1])/2; yy=(tub[2]+tub[3])/2
enamel=material('17  Banheira | branco mineral','eeeae2',.195,0,None,.47)
def signed(v,n):return copysign(abs(v)**n,v)
profile=[(.265,.623,.012),(.295,.657,.026),(.31,.69,.065),(.36,.78,.29),(.395,.849,.529),(.40,.86,.572),(.398,.858,.592),(.390,.85,.596),(.363,.82,.596),(.352,.809,.585),(.343,.798,.553),(.333,.766,.468),(.288,.65,.227),(.243,.54,.129),(.19,.42,.105),(.105,.236,.103)]
aa=Batch();ct=96
for j,(rx,ry,z) in enumerate(profile):
    for k in range(ct):
        a=2*pi*k/ct;aa.v.append((xx+rx*signed(cos(a),.784),yy+ry*signed(sin(a),.784),2.95+z))
    if j:
        for k in range(ct):
            p=(j-1)*ct+k;q=(j-1)*ct+(k+1)%ct
            aa.f.append((p,q,q+ct,p+ct));aa.i.append(0)
aa.f.extend([tuple(reversed(range(ct))),tuple(range(len(aa.v)-ct,len(aa.v)))]);aa.i.extend([0,0])
aa.end('Banheira | 1,72 × 0,80 m',enamel,smooth=True)
cyl('Ralo da banheira',inox,xx,yy-.18,3.052,.006,.044)
cyl('Misturador de piso',brass,1.102,.863,2.954,.78,.025)
cyl('Base | misturador',brass,1.102,.863,2.954,.028,.068)
pipe('Bica curva • banho',brass,[(1.102,.863,3.726)]+[(1.102-.092*(1-cos(j*pi/14)),.863,3.726+.092*sin(j*pi/14)) for j in range(1,8)]+[(.858,.863,3.818),(.858,.863,3.738)],.021)
ln('Comando | banho',brass,(1.109,.863,3.624),(1.109,1.019,3.652),.013)
# Esteira amovível em madeira sobre a borda
for i in range(4):cb('Suporte de banho',deck,.58,1.713+i*.058,3.566,.863,.051,.025,.007)
cyl('Saboneteira',cer,.413,1.8,3.579,.021,.081)
cyl('Vela de banho',linen,.67,1.8,3.579,.098,.048)
shower(3.13,.68,2.95,-1)
for z in (3.977,4.932):ln('Fixação de ducha',inox,(3.13,.68,z),(3.197,.68,z),.027)
box('Ducha da suíte | piso',wet,1.90,3.20,.014,1.35,2.954,2.956)
cb('Ducha | divisória',clear,1.901,.69,3.996,.014,1.34,2.08)
cb('Ducha | fixo frontal',clear,2.984,1.355,3.996,.426,.014,2.08)
cb('Ducha | soleira',inox,1.901,.688,2.963,.024,1.34,.017)
for x0 in [1.901,2.771]:cyl('Ducha | perfil',inox,x0,1.355,2.957,2.086,.008)
cb('Ralo | ducha da suíte',inox,2.553,1.226,2.958,1.116,.055,.006)
cb('Apoio para frascos',inox,3.091,.996,3.921,.194,.379,.027,.009)
for j,colr in enumerate((sage,ochre)):
    cyl('Frasco',colr,3.081,.915+.137*j,3.938,.167,.038)
    cyl('Tampa',brass,3.081,.915+.137*j,4.104,.029,.019)
# um espelho neutro na bancada da suíte
for o in child(M,'M 05').objects:
    if o.name.startswith('Espelho'):o.data.materials[0]=reflex
note('Banheiros')

# Paisagismo e produção
col('L 13   •   Tanque de tilápias | fundo',L)
for o in list(child(L,'L 04').objects):
    if not o.name.startswith('Canteiro'):
        o.location+=V((params['tanque'][0]+9.60,params['tanque'][2]-19.4,0))
        moved(o,C)
child(L,'L 04').name='L 04   •   Horta'
# refazer a faixa de grama de modo a ter o tanque escavado no fundo
drop(next(o for o in allnamed('Terreno • cota') if abs(o.location.y-15)<.1))
runpiece(775,776)
x,X,y,Y=params['tanque']
for rec in [(-22,38,-20,y),(-22,38,Y,-10),(-22,x,y,Y),(X,38,y,Y),params['tanque_anterior']]:turf(*rec)
ban=allnamed('Bananeira')[0]
for u,v in params['bananas_novas']:clone(ban,(u,v,-.15),U(.84,1.11),'Bananeira | pomar do fundo')
for a in (x-.08,X+.08):cb('Sisteminha • contenção',con,a,(y+Y)/2,-.112,.153,Y-y+.32,.133,.012)
for a in (y-.08,Y+.08):cb('Sisteminha • borda',con,(x+X)/2,a,-.112,X-x,.153,.133,.012)
for i in range(6):cb('Passo • apoio do tanque',anti,24.69+i*.575,-11.157,-.131,.497,.738,.069,.012)
for i in range(7):cb('Passo • galinheiro',anti,25.22,-10.507+i*.607,-.131,.75,.504,.068,.012)
al=child(L,'L 10');al.name='L 10   •   Alameda  |  três ciprestes à direita'
for j,o in enumerate(sorted(allnamed('Cupressus sempervirens'),key=lambda v:v.name)):
    if j>=3:drop(o)
    else:o.location=V((*params['ciprestes'][j],-.15))
for o in allnamed('Capim • pastagem'):
    x,y,z=V(o.location)
    if 4.35<x<6.38 and 36.00<y<52.10:o.location=V((x+6.667,36.4+.59*(y-36.0),z))
# Faixa livre para brincar
col('L 14   •   Gramado | brincar',L)
chalk=material('18  Trave • esmalte pérola','eee8dd',.38,.18)
net=material('18  Rede de algodão','e9e0c3',.72)
for sign in (-1,1):
    yc=23.8+sign*4.10
    for dx in (-1.12,1.12):
        u=-6.7+dx
        cyl('Trave móvel',chalk,u,yc,-.15,1.335,.037)
        ln('Pé de rede',chalk,(u,yc,-.119),(u,yc+sign*.699,-.119),.026)
        ln('Arco de rede',chalk,(u,yc,1.173),(u,yc+sign*.699,-.12),.022)
    ln('Travessão',chalk,(-7.82,yc,1.169),(-5.58,yc,1.169),.036)
    a=Batch()
    for i in range(25):
        u=-7.82+i*2.24/24;rodgeo(a,(u,yc,1.153),(u,yc+sign*.698,-.143),.003,None,5)
    for j in range(15):
        t=j/14;rodgeo(a,(-7.82,yc+t*sign*.698,1.153-t*1.296),(-5.58,yc+t*sign*.698,1.153-t*1.296),.003,None,5)
    a.end('Rede trançada',net)
ball=orb('Bola • gramado',cer,-6.43,23.38,-.039,.111,.111,.111,k=32)
for i in range(12):
    ang=i*2.39996;t=acos(1-(i+.5)/6);d=Vector((cos(ang)*sin(t),sin(ang)*sin(t),cos(t)));p=Vector((-6.43,23.38,-.039))
    rod('Bola • pentágono',gran,p+d*.10,p+d*.1115,.036,k=5)
# Uma frutífera passa à borda da clareira, sem apagar as outras
col('L 15   •   Clareira | fonte e banco de cumaru',L)
pr=params['praca'];cx,cy=pr['centro']
shade=next(o for o in allnamed('Pomar • frutífera') if (o.location-V((cx,cy,-.15))).length<.01)
shade.location=V((*pr['arvore'],-.15));shade.scale=(1.958,1.958,1.74);shade.name='Pomar • copa de sombra';moved(shade,C)
limestone=material('18  Pedra | São Tomé','aba08a',.78,0,('e3d4b4',6,.003,68))
trav=material('18  Travertino | bica','ac9276',.54,0,('e0c7a5',6.8,.0012,102,(1,1,3)))
pavers=[material('18  Calçamento | %d'%j,c,.81,0,('e6d9c3',7,.0022,63)) for j,c in enumerate(('b59975','b5a27e','ac9b84','c4b599','c9b69d','c7bca6'))]
jet=material('18  Água • reflexo','aad4d6',.199,.32,None,.41)
mosaic=material('18  Fonte | verde mineral','25504d',.24,.19,('729589',12,.0011,39),.35)
cyl('Praça • leito de areia',gravel,cx,cy,-.166,.047,3.197,k=144)
def ring(r,R,n,z,Z,materials,tag):
    a=Batch()
    for i in range(n):
        h0=pi*2/n;lo=i*h0+.004/r;hi=lo+h0-.008/r
        a.add([(cx+rad*cos(t),cy+rad*sin(t),z0) for z0 in (z,Z) for rad,t in ((r,lo),(R,lo),(R,hi),(r,hi))],ff,random.randrange(len(materials)))
    a.end(tag,materials,.002)
for j in range(9):
    rr=.87+j*.236;ring(rr,rr+.231,round((rr+.1)*2*pi/.316),-.137,-.094,pavers,'Clareira • anel de pedra')
ring(2.996,3.2,82,-.15,-.083,[limestone],'Clareira • guia')
for j in range(13):
    u=-5.36+j*.637;v=36+.59*sin(pi*j/12)
    cb('Passo • clareira',limestone,u,v,-.134,.501,.862,.079,.015)
def lathe(tag,ma,profile,steps=96):
    vs=[];fs=[]
    for j,(r,z) in enumerate(profile):
        for i in range(steps):
            t=i*pi*2/steps;vs.append((cx+cos(t)*r,cy+sin(t)*r,z))
            if j:
                p=(j-1)*steps+i;q=(j-1)*steps+(i+1)%steps
                fs.append((p,q,q+steps,p+steps))
    return mesh(tag,vs,fs,ma,smooth=True)
lathe('Fonte • bacia de pedra',trav,[(.01,-.111),(.793,-.111),(.816,-.081),(.818,-.023),(.774,.014),(.755,.115),(.778,.189),(.861,.215),(.88,.237),(.879,.267),(.861,.287),(.748,.287),(.728,.264),(.717,.189),(.687,.026),(.01,.026)])
cyl('Fonte • fundo',mosaic,cx,cy,.035,.091,.707,k=96)
cyl('Fonte • água',water,cx,cy,.134,.054,.724,k=108)
lathe('Chafariz • pedestal',trav,[(.19,.104),(.194,.206),(.152,.256),(.106,.341),(.101,.517),(.142,.556),(.136,.591),(.238,.64),(.312,.715),(.364,.759),(.368,.795),(.324,.796),(.279,.751),(.015,.674)])
cyl('Fonte • prato',mosaic,cx,cy,.743,.036,.302,k=72)
cyl('Fonte • bico',brass,cx,cy,.769,.113,.036,.026)
for i in range(8):
    t=2*pi*i/8
    pipe('Fonte • filete',jet,[(cx+(.341+.191*v)*cos(t),cy+(.341+.191*v)*sin(t),.79+.047*v-.647*v*v) for v in [u/23 for u in range(24)]],.008)
    for rad in (.042,.069):
        pipe('Água • ondulação',jet,[(cx+.534*cos(t)+rad*cos(q*pi/18),cy+.534*sin(t)+rad*sin(q*pi/18),.188) for q in range(37)],.0016)
for i in range(7):
    t=i*2*pi/7
    pipe('Chafariz • jato',jet,[(cx+.185*cos(t)*v,cy+.185*sin(t)*v,.876+1.12*v-1.208*v*v) for v in [j/32 for j in range(33)]],.005)
# banco angulado tangente à praça
bx,by=pr['banco']
def bp(u,v,z):return (bx+.729*u-.684*v,by-.684*u-.729*v,z)
for i in range(6):
    v=-.235+i*.094
    bar('Banco • assento',deck,bp(-1,v,.365),bp(1,v,.365),.083,.046,.007)
for i in range(5):
    v=.27+i*.021
    bar('Banco • encosto',deck,bp(-1,v,.486+.097*i),bp(1,v,.486+.097*i),.042,.082,.007)
for u in (-.784,.784):
    for v in (-.191,.192):
        bar('Banco • suporte',steel,bp(u,v*1.24,-.091),bp(u,v,.335),.047,.048)
        cyl('Banco • parafuso',brass,*bp(u,v,.388),.004,.01,k=10)
    bar('Banco • base',steel,bp(u,-.252,.329),bp(u,.26,.329),.055,.044)
    bar('Banco • montante',steel,bp(u,.246,.311),bp(u,.396,.919),.04,.04)
    bar('Banco • braço',deck,bp(u,-.23,.596),bp(u,.31,.596),.061,.039,.006)
    bar('Banco • apoio',steel,bp(u,-.139,.37),bp(u,-.139,.589),.034,.035)
for i in range(54):
    t=U(2.12,4.905);rad=U(3.28,3.58)
    clone(allnamed('Agapanto')[0],(cx+rad*cos(t),cy+rad*sin(t),-.15),U(.36,.98),'Bordadura • clareira')
note('Paisagismo')

sA=variant('10   •   Social A | dois banheiros',[B,TA,M,R,L,I,LL])
sD=variant('11   •   Suíte D | duas duchas',[B,T,MD,R,L,I,LL])
cams={n:mk.camera for mk in sc.timeline_markers for n in [mk.frame]}
def fcam(n,tag,p,t,l,shift=0):
    if n in cams:
        old=cams[n]
        for mk in list(sc.timeline_markers):
            if mk.camera==old:sc.timeline_markers.remove(mk)
        drop(old)
    o=camera('F%02d   •   '%n+tag,p,t,FX,l,shift=shift);cams[n]=o
    mk=sc.timeline_markers.new('%02d  '%n+tag,frame=n);mk.camera=o
    return o
fcam(2,'Alameda | lado direito',(8.22,50.33,1.77),(8.8,27.39,2.245),22,.057)
fcam(17,'Banheira | suíte I',(3.124,2.921,4.364),(.923,1.163,3.868),16,.02)
fcam(28,'Social B | acesso',(7.153,9.854,1.55),(9.38,8.471,1.04),15.4,.01)
fcam(29,'Social B | vista oposta',(11.453,9.865,1.51),(8.962,8.436,1.12),16.9,.012)
fcam(30,'Clareira | chegada',(-4.36,38.967,1.421),(-9.18,35.78,.72),29,.045)
fcam(31,'Clareira | do banco',(-10.142,34.733,1.155),(-8.817,36.18,.544),23,.052)
fcam(32,'Pomar e gramado',(-15.611,26.937,10.949),(-6.755,31.159,.845),20)
fcam(33,'Gramado | jogos',(-11.07,27.52,1.456),(-5.708,21.295,.69),22,.06)
fcam(34,'Tanque e galinheiro',(19.44,-17.72,4.278),(25.729,-11.09,.639),23,.021)
fcam(35,'Tanque | implantação',(21.388,-18.714,11.571),(26.177,-10.383,.08),22)
fcam(36,'Banho I | janela',(1.59,2.829,4.18),(.471,1.174,3.581),19,.054)
fcam(37,'Alameda | pedestres',(4.982,39.91,1.617),(4.232,18.515,1.896),23,.086)
fcam(38,'Praça | sobre a copa',(-4.317,39.894,4.63),(-9.011,35.688,.261),26)
sA.camera=camera('A  |  Social duplo',(8.961,9.875,1.496),(7.951,8.483,.915),sA.collection,14.1)
sD.camera=camera('D  |  Duas duchas',(1.627,2.95,4.56),(1.6,.56,4.06),sD.collection,15.1,shift=.02)
sc.frame_end=38;sc.frame_set(30);sc.camera=cams[30]



# Reservas subterrâneas e equipamentos. Volumes úteis nominais de estudo.
hyd=params['agua']
hu=col('L 16   •   Água  |  reservas e recalque',L)
blue=material('19  Água potável | azul','236ba6',.34,.18)
green=material('19  Pluvial | jade','128470',.34,.18)
for idx,(id0,paint) in enumerate([('P1',blue),('C1',green)]):
    x,y,rr,lit=hyd[id0];ht=lit/(1000*pi*rr**2);floor=-.46-ht
    lab=id0+' • '+str(lit)+' L'
    cyl(lab+' | base',con,x,y,floor-.117,.117,rr+.092,k=96)['Litros úteis propostos']=lit
    a=Batch()
    for j in range(96):
        t=j*2*pi/96;t2=(j+1)*2*pi/96
        a.add([(x+r*cos(u),y+r*sin(u),z) for z in [floor,-.265] for r,u in ((rr,t),(rr+.092,t),(rr+.092,t2),(rr,t2))],ff,0)
    skin=a.end(lab+' | parede',con);skin.display_type='WIRE'
    cyl(lab+' | laje',con,x,y,-.265,.092,rr+.098,k=72)
    if not idx:
        cyl('P1 • inspeção',inox,x,y,-.208,.151,.488,k=48)
        cyl('P1 • tampa',dark,x,y,-.057,.025,.44,k=48)
    cyl(lab+' | identificação',paint,x,y,-.032,.025,.276,k=48)
    cyl(lab+' | fecho',steel,x,y,-.007,.012,.171,k=48)
    for rad in (floor+.112,-.464):
        cyl(lab+' | nível',paint,x,y,rad,.043,rr-.01,k=72)
    key='B'+str(idx+1)
    z=floor+.221
    cyl(key+' • bomba submersível',paint,x,y,z,.496,.104,k=48)
    for i in range(7):cyl(key+' | anel',inox,x,y,z+i*.025,.014,.109)
    cyl(key+' | tampa',steel,x,y,z+.486,.079,.107,.042)
    cyl(key+' | coluna',paint,x,y,z+.552,-.68-(z+.552),.034)
    for altu in (z+.621,-.736):cyl(key+' | união',inox,x,y,altu,.045,.052)
    cyl(key+' | boia',ochre,x+.329,y,-.616,.149,.081)
    pipe(key+' | controle de nível',dark,[(x+.326,y,-.586),(x+.526,y,-.339),(x,y,-.245)],.009)
for key,pts in hyd['ramais'].items():
    path=[(x,y,-.68 if key=='B1' else -.83 if key!='calha' else -.405) for x,y in pts]
    if key=='B1':path=path[:-1]+[(5.15,1.78,9.376),(5.82,1.78,9.376),(5.82,1.434,9.376)]
    if key=='calha':
        path=[(-.115,19.26,-.15)]+path
        cyl('Tratamento pluvial | reserva de espaço',green,-.56,14.5,-.779,.701,.218)
    if key.startswith('B2'):
        path=[(-2.4,13,-.68)]+path+[(pts[-1][0],pts[-1][1],.33),(pts[-1][0]+(.324 if key=='B2T' else 0),pts[-1][1]-(.426 if key=='B2L' else 0),.33)]
        cyl(key+' | controle',brass,*pts[-1],.072,.129,.048)
        cb(key+' | manopla',green,*pts[-1],.151,.171,.041,.025,.004)
    pipe(key+' | percurso indicativo',blue if key=='B1' else green if key!='calha' else steel,path,.037 if key!='calha' else .062)
# Estudo de corte com reservatórios abertos
corte=variant('14   •   Água  |  reservas em corte',[])
corte.world=scene(3).world
cc=col('14   /   Corte de estudo',corte.collection)
for o in hu.objects:
    if not ('parede' in o.name or 'laje' in o.name or 'percurso' in o.name or 'nível' in o.name or 'inspeção' in o.name or 'tampa' in o.name or 'fecho' in o.name or 'identificação' in o.name):cc.objects.link(o)
for i,(key,m) in enumerate([('P1',blue),('C1',green)]):
    x,y,r,lit=hyd[key];bottom=-.46-lit/(1000*pi*r*r)
    a=Batch()
    for j in range(56):
        t=pi+.14+j*pi/56;t2=t+pi/56
        a.add([(x+rd*cos(u),y+rd*sin(u),z) for z in [bottom,-.265] for rd,u in ((r,t),(r+.092,t),(r+.092,t2),(r,t2))],ff,0)
    a.end(key+' • meia seção',con,.004)
    cyl('Corte | base de apoio',anti,x,y,-3.412,bottom-.117+3.412,r+.093,k=72)
    for z in [bottom+.17,-.46]:
        pipe('Nível de referência',m,[(x+(r-.02)*cos(t),y+(r-.02)*sin(t),z) for t in [pi+.14+j*pi/56 for j in range(57)]],.031)
    pipe('Saída de recalque',m,[(x,y,-.68),(x,y-r-.48,-.68),(x,y-r-.48,-.15)],.034)
    for j in range(4):cyl('Fixação',steel,x+.31*cos(j*pi/2),y+.31*sin(j*pi/2),bottom-.003,.053,.042)
box('Corte | plano de apoio',anti,-11,4,5,21,-3.467,-3.412)
corte.camera=camera('Corte | bombas',(-2.71,21.672,1.75),(-3.984,13.0,-1.589),corte.collection,scale=8.60)
lightAt('Corte | estúdio',(-6,17,6),(-3.7,12.11,-2),1154,6,corte.collection)
lightAt('Corte | lateral',(1,12,1),(-4,13,-2),674,4,corte.collection,color=(.74,.89,1))
# Luz rebatida sob o pomar
lightAt('Clareira | luz refletida',(-6.85,37.25,5.612),(-9.78,35.74,.215),1315,5,I,color=(1,.89,.74))
lightAt('Clareira | recorte',(-11,32.8,4.74),(-9.48,35.13,.123),791,3.7,I,color=(1,.81,.53))
fcam(32,'Gramado livre',(-5.683,16.882,11.52),(-6.45,24.6,0),21)
fcam(38,'Praça | sob as copas',(-5.511,38.127,4.831),(-9.21,35.787,.183),23)
for i,num,name,reflevel,va in [(3,12,'Térreo A',T,TA),(4,13,'Mezanino D',M,MD)]:
    s=scene(i).copy();s.use_fake_user=True;s.name='%02d   •   '%num+name+' | planta'
    s.collection.children.unlink(reflevel);s.collection.children.link(va)
    s.render.filepath='//Render/'+str(num)+'-'
# Uma só câmera, sem vínculos de câmeras nos marcadores de capítulos
exec('\n'.join(i for i in (wdir/'v9.py').read_text().splitlines() if i.startswith(('shots=[]','def take(','take('))))
shots[1]=('Alameda',(8.54,52.33,1.715),(8.4,37.25,1.74),(8.83,26.15,1.98),23,(8.52,15.89,2.18),.073)
take('Aproximação a pé',(4.15,36.05,1.562),(4.22,21.35,1.585),(4.36,18,1.89),23,(4.72,12.08,1.95),.065)
take('Social único',(7.199,9.818,1.509),(7.99,9.591,1.471),(9.253,8.375,1.091),15.4,(10.41,8.514,1.131),.012)
take('Banho com vista',(3.119,2.908,4.373),(1.567,2.779,4.21),(1.422,1.078,3.904),17,(.445,1.147,3.639),.036)
take('Clareira',(-3.96,38.98,1.521),(-6.83,37.468,1.303),(-9.18,35.78,.722),27,(-9.74,35.47,.61),.038)
take('Tanque e galinheiro',(18.66,-18.366,5.141),(20.296,-16.842,3.2),(25.73,-11.5,.715),22,(25.88,-10.355,.49),.022)
take('Gramado',(-11.231,27.562,1.539),(-10.337,25.176,1.408),(-5.63,21.29,.73),22,(-4.276,18.41,.979),.06)
from mathutils import Quaternion
toc=[];f=1
dolly=tour.collection.children.get('08   /   Movimentos de câmera') or tour.collection
cam=camera('PASSEIO  |  percurso único',(8,66,1.62),(8,54,1.51),dolly,24)
cam.rotation_mode='QUATERNION';tour.camera=cam
for n in [1,2,23,7,9,24,10,8,11,12,13,14,15,16,25,18,19,20,21,27,5,4,28,26,22]:
    name,p,q,a,l,b,sh=shots[n-1]
    dur={2:384,23:410,7:252,9:240,14:240,25:240,26:288,22:312}.get(n,192)
    toc.append([f,f+dur-1,name])
    tour.timeline_markers.new('%02d  '%len(toc)+name,frame=f)
    last=None
    for j in list(range(0,dur-1,4))+[dur-1]:
        t=j/(dur-1);t=.22*t+.78*t*t*(3-2*t)
        cam.location=V(p).lerp(V(q),t)
        qt=(V(a).lerp(V(b),t)-cam.location).to_track_quat('-Z','Y')
        if last and qt.dot(last)<0:qt.negate()
        last=qt.copy();cam.rotation_quaternion=qt
        for k in ('location','rotation_quaternion'):cam.keyframe_insert(data_path=k,frame=f+j)
        if j==0 or j==dur-1:
            cam.data.lens=l;cam.data.shift_y=sh
            for k in ('lens','shift_y'):cam.data.keyframe_insert(data_path=k,frame=f+j)
    f+=dur
tour.frame_start=1;tour.frame_end=f-1;tour.frame_set(1);tour.render.fps=24;tour.render.filepath='//Render/Passeio-'
tour['Índice']='25 trechos suaves. Marcadores sem troca de câmera. Arraste o cursor na linha do tempo.'
sc.name='01   •   Casa R10  |  38 vistas fixas';FX.name='07   /   Câmeras fixas  |  quadros 1 a 38'
sc['Estudo']='Casa de sítio • Bahia • R10';sc['Visita']='08 • câmera única • 25 trechos';sc['Água']='P1 5.000 L e C1 20.000 L propostos, independentes. Ver 14.'
sc['Banheiros']='B e I em uso. 10 e 12 social A. 11 e 13 suíte D.'
sc.frame_set(30);sc.camera=cams[30];bpy.context.window.scene=sc
for screen in bpy.data.screens:
    for ar in screen.areas:
        if ar.type=='VIEW_3D':
            sp=ar.spaces.active;sp.use_local_camera=False;sp.camera=sc.camera;sp.clip_end=700
            sp.overlay.show_overlays=False;sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
            sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=6
bpy.context.view_layer.update()
for tx in bpy.data.texts:
    if 'LEIA-ME' in tx.name:
        tx.clear();tx.name='LEIA-ME • R10'
        tx.write("""CASA DE SÍTIO   /   R10     •     BAHIA
01   Vistas fixas. Setas esquerda e direita para mudar de câmera. F12 para a foto.
02–05   Subsolo, térreo B, mezanino I e cobertura. 06   Explodida. 07   Terreno.
08   Passeio manual. Uma câmera em 25 trechos. Arraste a linha do tempo.
09   Portal com viga. 10–11   Banheiros alternativos. 12–13   Suas plantas.
14   Corte das reservas e bombas. P1 5.000 L, C1 20.000 L. Estudo sem dimensionamento.
Consulte Abrir.html e Projeto-R10.md na pasta desta revisão.

PASSEIO  /  INÍCIO E FIM DE CADA TRECHO
"""+'\n'.join('%4d – %4d   %s'%tuple(row) for row in toc))
import ast
geo={'passeio':toc,'fotos':{str(n):o.name.split('•')[-1].strip() for n,o in sorted(cams.items())},'cenas':{s.name[:2]:s.name.split('•')[-1].strip() for s in bpy.data.scenes},'lago':ast.literal_eval(base[827].split('=')[1]),'elementos':[]}
for o in sc.objects:
    if o.name.startswith(('Pomar •','Bananeira','FV •','Coletor solar • moldura','Claraboia da suíte','Faixa translúcida','Círculo de bananeiras','Galinha caipira','Cabra •','Tilápia')):
        bv=[V(o.matrix_world@Vector(v)) for v in o.bound_box]
        rect=[fn(pt[k] for pt in bv) for k in [0,1] for fn in (min,max)]
        geo['elementos'].append([o.name, *[round(v,4) for v in [o.location.x,-o.location.y,*rect]]])
(out/'Fontes'/'geometria.json').write_text(json.dumps(geo,ensure_ascii=False,indent=2))
assert len(allnamed('Cupressus'))==3 and len(sc.timeline_markers)==38
assert sum(o.type=='CAMERA' for o in tour.objects)==1 and len(toc)==25
assert not bpy.utils.blend_paths()
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Casa-Sitio-R10.blend'),compress=True)
print('R10 salva',len(sc.objects),len(bpy.data.scenes),flush=True)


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

if "--fotos" in sys.argv:render10(list(range(1,39))+[102,103,104,105,106,107,109,110,111,112,113,114],True)
