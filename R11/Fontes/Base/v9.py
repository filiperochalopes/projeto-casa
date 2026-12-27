import bpy,os,math,sys,random,time,re
from math import *
from pathlib import Path
from mathutils import Vector, Matrix
from collections import defaultdict
root=Path(__file__).resolve().parent.parent
wdir=root/'work'; out=root/'outputs'; rev=wdir/'rev9'
t0=time.time(); random.seed(4223)
U=random.uniform;pick=random.choice
sc=bpy.context.scene
assert bpy.app.background and bpy.data.filepath.endswith("Casa-Sitio-v8.blend") and len(sc.timeline_markers)==9
B,T,M,R,L,I=list(sc.collection.children)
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
# Perímetro interno aos limites do lote
for o in allnamed('Cerca •')+allnamed('Estacionamento externo'):
    if o.name.startswith('Estacionamento') or o.location.x<-20 or o.location.x>37 or o.location.y>19.85 or o.location.y<-59.7:drop(o)
col('L 08   •   Divisas | blocos vibroprensados e gradil',L)
blocos=[material('11  Blocos de concreto • '+str(i+1),c,.85,0,(c2,4.4,.0021,145)) for i,(c,c2) in enumerate([('888884','c1c1b9'),('898985','cecbc4'),('94918b','c6c5be'),('82827f','c3c0b7'),('92908c','d4cfc6')])]
grout=material('11  Argamassa cinza','787671',.94,0,('aaa7a0',5,.0015,76))
cap=material('11  Chapim pingadeira','b6b2a8',.74,0,('d7d1c7',2,.0018,65))
z0=-.15
gate=8.65; gy=53.82
def wallLine(tag,p,q,low=False,last=False):
    dx=q[0]-p[0];dy=q[1]-p[1];l=hypot(dx,dy);an=atan2(dy,dx)
    n=round(l/3.35); top=.8 if low else 2.2
    def place(o):
        o.rotation_euler[2]=-an;o.location=V((*p,z0));return o
    a=Batch();r=Batch();u=Batch();g=Batch(); f=Batch()
    for j in range(n+(1 if last else 0)):
        x=j*l/n
        for k in range(12):
            a.box(x-.161,x+.161,-.161,.161,.2*k+.005,.2*(k+1)-.005,random.randrange(5))
        r.box(x-.153,x+.153,-.153,.153,0,2.4)
        u.box(x-.198,x+.198,-.198,.198,2.397,2.469)
    for j in range(n):
        x=j*l/n+.161;X=(j+1)*l/n-.161
        r.box(x,X,-.085,.085,0,top)
        for row in range(round(top/.2)):
            m=ceil((X-x)/.415);b=(X-x)/m
            for k in range(m+row%2):
                left=x+(k-row%2*.5)*b
                a.box(max(x,left)+.005,min(X,left+b)-.005,-.095,.095,row*.2+.005,row*.2+.195,random.randrange(5))
        u.box(x,X,-.123,.123,top,top+.052)
        if low:
            for zz in (.9,2.237):f.box(x,X,-.021,.021,zz-.022,zz+.022)
            for k in range(1,ceil((X-x)/.066)):
                t=x+.066*k
                g.box(t-.003,t+.003,-.003,.003,.9,2.236)
            for k in range(8):
                z=.938+.178*k;g.box(x,X,-.009,-.002,z-.003,z+.003)
            g.box((x+X)/2-.016,(x+X)/2+.016,-.012,.012,.91,2.23)
    for batch,na,ma,b in [(a,' • blocos 39 × 19',blocos,0),(r,' • juntas',grout,0),(u,' • capas',cap,.004),(g,' • malha galvanizada',silver,0),(f,' • gradil',silver,.004)]:
        if batch.v:place(batch.end(tag+na,ma,b,origin=(0,0,0)))
F=59.79;A=-21.79;D=37.79;K=-19.79
wallLine('Fundo | mata',(A,K),(D,K),True)
wallLine('Oeste',(D,K),(D,F))
wallLine('Leste',(A,F),(A,K))
wallLine('Testada leste',(gate-8.0,F),(A,F))
wallLine('Testada oeste',(D,F),(gate+8.0,F))
wallLine('Ala do portal • leste',(gate-3.02,gy),(gate-8.0,F))
wallLine('Ala do portal • oeste',(gate+8.0,F),(gate+3.02,gy))
# Pátio de espera em V. Piso abaixo do vão e caminho ao estacionamento
for o in allnamed('Alameda'):drop(o)
box('Alameda • 4 m',gravel,6.65,10.65,32.37,52,-.154,-.133)
box('Bolsão de visitas',gravel,13.7,23.7,49.64,54.22,-.158,-.128)
plane('Ligação do bolsão',gravel,[(10.62,46.45,-.126),(15,49.65,-.126),(14.75,54.2,-.126),(10.49,51.35,-.126)])
plane('Boca de acesso',gravel,[(gate-2,51.7,-.121),(gate+2,51.7,-.121),(gate+2.7,gy,-.121),(gate+8.1,60.1,-.121),(gate-8.1,60.1,-.121),(gate-2.7,gy,-.121)])
box('Rua • cascalho',gravel,-125,125,60,68,-.18,-.136)
for s in (-1,1):
    bar('Guia do portal',cap,(gate+s*2.58,gy+.42,-.092),(gate+s*7.65,60,-.092),.137,.106,.009)
    bar('Meio-fio | seixo',cap,(gate+s*2.043,32.4,-.117),(gate+s*2.043,46.35 if s==1 else 51.65,-.117),.096,.085)
# pilares de pedra, cornija escalonada e luminárias
col('L 09   •   Portal | pedra, serralheria e cumaru',L)
stones=[material('12  Pedra quartzítica • '+str(i+1),c,.81,0,(e,4.6,.010,29,(1,1,2.7))) for i,(c,e) in enumerate([('827565','d2c4ac'),('8d8073','cdc2ae'),('807264','b9a993'),('928271','dacaaf'),('756657','bcac95')])]
iron=material('12  Ferro forjado grafite','232325',.41,.68,('44403c',12,.0006,91))
carv=material('12  Bronze envelhecido','5b4933',.36,.58,('b69459',6,.00075,74))
glow=material('12  Vidro opalino aceso','ffdfa5',.33,glow=3.3)
planks=[material('12  Cumaru • folha %d'%i,a,.36,0,(b,3,.0011,33,(9,7,.47)),.16) for i,(a,b) in enumerate([('613923','b27b51'),('704126','c48351'),('683823','b87c4d'),('7d4b30','c68b5a'),('68402c','a56c44')])]
for s in (-1,1):
    x=gate+s*3.05
    cb('Portal | núcleo',grout,x,gy,1.31,.818,.818,2.9)
    a=Batch()
    for j in range(13):
        z=-.14+j*.22; f=.463+U(-.011,.007)
        seam=x+U(-.14,.14)
        for lo,hi in ([(x-f,x+f)] if j%3==0 else [(x-f,seam-.006),(seam+.006,x+f)]):
            for t in (-1,1):a.box(lo,hi,gy+.427*t-.033,gy+.427*t+.033,z,z+.207,random.randrange(5))
        for t in (-1,1):a.box(x+.427*t-.033,x+.427*t+.033,gy-.395,gy+.395,z,z+.207,random.randrange(5))
    a.end('Pilar • cantaria',stones,.008)
    for z,w,d in [(-.025,1.00,.2),(2.74,1,.075),(2.83,1.116,.114),(2.93,1.227,.09)]:cb('Portal • cornija',cap,x,gy,z,w,w,d,.009)
    for z,w,h0 in [(3.025,.44,.11),(3.135,.28,.116),(3.211,.55,.072),(3.946,.56,.058)]:cb('Lanterna • moldura',iron,x,gy,z,w,w,h0,.009)
    cb('Lanterna • opalina',glow,x,gy,3.573,.407,.407,.682,.012)
    for a0 in (-.222,.222):
        for b0 in (-.222,.222):cb('Lanterna • aresta',iron,x+a0,gy+b0,3.565,.037,.037,.705,.003)
    mesh('Lanterna • telhado de quatro águas',[(x+a,gy+b,3.973) for a,b in [(-.312,-.312),(.312,-.312),(.312,.312),(-.312,.312)]]+[(x,gy,4.205)],[(0,3,2,1)]+[(i,(i+1)%4,4) for i in range(4)],iron)
    orb('Lanterna • pinha',carv,x,gy,4.222,.046,.046,.06)
    lamp('Luz do portal',x,gy+.54,3.21,45,.77,(1,.62,.31))
    cb('Âncora • portal',iron,x,gy+.472,1.8,.154,.043,.479,.019)
    cyl('Pino • portal',carv,x,gy+.511,1.59,.42,.036)
    for z in (1.57,2.028):orb('Pino • bola',carv,x,gy+.51,z,.049,.049,.055)
# Duas folhas que se abrem para dentro. Curva em S e volutas.
hinges=[]
for s in (-1,1):
    old=set(C.objects)
    d=2.528
    def X(t):return gate+s*(d-t)
    def arc(t):return 2.036+.558*(.5-.5*cos(pi*t/d))
    def ribbon(n,z,wide,thick,m,offset=0):
        a=Batch()
        for k in range(58):
            t=d*k/58;e=d*(k+1)/58
            a.box(*sorted([X(t),X(e)]),gy-wide/2+offset,gy+wide/2+offset,lambda x,y:arc(d-abs(x-gate))+z,lambda x,y:arc(d-abs(x-gate))+z+thick)
        a.end(n,m)
    ribbon('Arco • perfil abaulado',0,.113,.082,iron);ribbon('Arco • filete',.080,.122,.017,carv)
    ribbon('Arco • travessa',-.257,.094,.055,iron)
    for t in (.017,d-.049):
        cb('Montante de portão',iron,X(t),gy,arc(t)/2,.095,.122,arc(t)+.211,.008)
        if t>d*.5:
            cyl('Ponteira',iron,X(t),gy,2.694,.111,.037,.056)
            orb('Ponteira • bronze',carv,X(t),gy,2.832,.059,.059,.078)
    for z in (.004,.193):cb('Travessa de soleira',iron,X(d/2),gy,z,d-.043,.096,.073,.005)
    for i in range(16):
        a=.139+(d-.31)*i/16;b=.139+(d-.31)*(i+1)/16
        box('Portão • tábua vertical',pick(planks),*sorted([X(a+.003),X(b-.003)]),gy-.033,gy+.033,.222,lambda x,y:arc(d-abs(x-gate))-.345,.005)
    for t in (.135,d-.155):cb('Cercadura • ferro torcido',iron,X(t),gy,arc(t)/2-.05,.033,.085,arc(t)-.515,.003)
    ribbon('Cercadura • topo',-.351,.083,.032,iron)
    for t in (.118,.691,1.26,1.82,2.378):
        for sign in (-1,1):
            if t+sign*.275<.065 or t+sign*.275>d-.11:continue
            pts=[]
            for i in range(42):
                a=i/41*2.45*pi;rad=.094*(1-.88*i/41)
                u=t+sign*(.126+rad*1.42*cos(a));v=rad*sin(a)
                pts.append((X(u),gy,arc(u)-.101+v))
            pipe('Voluta • forja',iron,pts,.012)
        orb('Roseta',carv,X(t),gy+.021,arc(t)-.10,.031,.022,.031)
    for t in (.088,d-.111):
        for v in (-1,1):
            pipe('Entrelace de bordo',iron,[(X(t+.025*sin(i*.24)*v),gy, .229+(arc(t)-.5)*i/170) for i in range(171)],.0075)
    for v in (-1,1):pipe('Entrelace inferior',iron,[(X(.071+i*(d-.174)/270),gy,.099+.044*sin(i*.253)*v) for i in range(271)],.009)
    for z in (.33,1.83):
        cyl('Gonzo',iron,X(-.022),gy,z-.097,.194,.048)
        cb('Dobradiça',iron,X(.112),gy+.052,z,.324,.032,.053,.006)
    cb('Espelho da fechadura',iron,X(d-.062),gy+.076,1.134,.126,.047,.316,.014)
    for z in (1.056,1.216):rod('Fixação de latão',carv,(X(d-.062),gy+.07,z),(X(d-.062),gy+.146,z),.022)
    cyl('Puxador | portão',carv,X(d-.062),gy+.148,1.041,.194,.017)
    leaf=set(C.objects)-old
    o=obj('Eixo do portão • '+('direita' if s>0 else 'esquerda'),None,(X(0),gy,0))
    o.empty_display_size=.16
    for ob in leaf:ob.parent=o;ob.location-=o.location
    hinges.append((o,s))
note('Divisas e portal')
col('L 10   •   Alameda | cinco ciprestes italianos',L)
sh=allnamed('Agapanto')[0]; trees=allnamed('Pomar • frutífera')[:4]
needles=[material('13  Cipreste • '+str(i),m,.76) for i,m in enumerate(('192f1f','344e23','485f2b','526b23','658233','869649','253d1f'))]
def cipreste():
    a=Batch()
    rodgeo(a,(0,0,0),(0,0,6.38),.135,.023,10,7)
    for j in range(980):
        v=U(.0,1); ang=j*2.39996+U(-.2,.2);z=.29+v*6.78
        radius=.671*(1-v**1.72)**.68*min(1,.36+v*10)**.44*(1+.089*sin(v*24))*U(.75,1.05)
        q=Vector((radius*cos(ang),radius*sin(ang),z))
        p=Vector((cos(ang)*.03,sin(ang)*.03,max(.2,z-.58)))
        e=q*.83+p*.17
        if j%3==0:rodgeo(a,p,e,.018,.009,5,6)
        for i in range(12):
            t=U(-1.45,1.45)+ang;w=U(.053,.157)*min(1,1.15-v+.27)
            point=e+Vector((cos(t)*w,sin(t)*w,U(-.114,.222)))
            tip=point+Vector((cos(t)*w*.61,sin(t)*w*.61,U(.106,.346)))
            side=Vector((-sin(t)*.075,cos(t)*.075,.004))
            mid=point.lerp(tip,.46);k=pick([0,1,1,2,2,3,4,5,6,6])
            a.add([point,mid+side,tip,mid-side,mid+Vector((.054*cos(t),.054*sin(t),.01))],[(0,4,1),(1,4,2),(2,4,3),(3,4,0)],k)
    return planted(a,'Cupressus sempervirens • 01',needles+[bark])
cy=cipreste();cy.location=V((5.20,50.78,-.15))
for j,(y,s) in enumerate([(47.04,1.07),(43.30,.95),(39.56,1.11),(35.82,1.02)]):clone(cy,(5.20,y,-.15),(1.05,1.05,s),'Cupressus sempervirens • 0%d'%(j+2))
for i in range(11):
    for sign in (-1,1):
        xx=gate+sign*(3.82+U(.38,2.01)+i*1.13);yy=U(50.26,56.44) if sign<0 else U(57.2,57.46)
        if sign>0 and i<3:continue
        clone(pick(trees),(xx,yy,-.15),U(1.1,1.88),'Bosque • testada')
for k in range(17):clone(pick(trees),(U(41,51),-21+k*5,-.165),U(1.3,2.0),'Mata além do lote')
for s in (-1,1):
    for j in range(39):
        f=U(.12,.96);x=gate+s*(2.8+5.01*f+U(-.17,.24));y=gy+f*6.18
        clone(sh,(x,y,-.14),U(.4,1.24),'Capim-da-beira')
    for j in range(45):
        x=gate+s*U(8.2,19.4);y=U(60.03,60.43)
        clone(sh,(x,y,-.136),U(.56,1.33),'Borda de rua')
    for j in range(5):
        y=34.12+j*3.76;x=gate+s*2.35
        if s==1 and j>3:continue
        cb('Balizador de caminho',iron,x,y,.16,.126,.126,.6,.01)
        cb('Luz balizadora',glow,x,y,.426,.132,.132,.072,.006)
# capins no campo e textura de transição no cascalho
def tufts():
    a=Batch()
    for j in range(124):
        x=U(-.46,.46);y=U(-.45,.45);ang=U(0,6.28)
        sprout(a,(x,y,-.004),ang,U(.038,.148),U(.007,.02),U(.055,.219),U(.023,.082),pick([1,2,4,5,6,8]),3)
    return planted(a,'Capim • touceira')
tu=tufts();tu.location=V((3.7,42,-.15))
for i in range(304):
    if i<93:x,y=U(20.5,35.4),U(26.1,48.62)
    elif i<163:x,y=U(21.5,35.28),U(-4,14.4)
    elif i<230:x,y=U(4.52,6.15),U(36.7,51)
    else:x,y=U(11.18,19.49),U(33,45.8)
    clone(tu,(x,y,-.15),U(.45,1.56),'Capim • pastagem')
a=Batch()
for k in range(2200):
    y=U(36.1,60.11);x=gate+pick([-1,1])*(1.88+max(y-52,0)*.68-U(-.25,.65))
    if y<52 and x>10.5 and y>46:continue
    r=U(.009,.049)
    a.add([(x+r,y,-.139),(x-r,y,-.144),(x,y+r,-.131),(x,y-r,-.137),(x+r*.2,y,-.115+r*.3)],[(0,2,4),(2,1,4),(1,3,4),(3,0,4)],random.randrange(5))
a.end('Seixo • margens da alameda',rocks)
note('Paisagismo')
shots=[]
def take(n,a,b,t,l=25,t2=None,shift=0):shots.append((n,a,b,t,l,t2 or t,shift))
take('O portal',(6.7,66.6,1.67),(8.28,62.28,1.72),(8.65,53.86,1.68),34,shift=.024)
take('Alameda dos ciprestes',(8.69,52.92,1.61),(8.57,44.61,1.66),(8.42,26.76,1.88),24,(10.57,24.81,1.97),.073)
take('Chegada ao sítio',(20.82,73.28,20.55),(18.46,70.01,17.45),(8.62,47.02,1.2),24,(8.62,42.41,1.4))

col('L 11   •   Criação | galinheiro e aprisco',L)
fur=[material('14  Pelagem • '+str(i),a,.82,0,(b,13,.00061,155)) for i,(a,b) in enumerate([('dfd0b7','fff3db'),('b37a45','dcaf7e'),('211f1c','3c3732'),('78472e','965e38'),('433124','605042'),('c9af86','e2d3b7'),('39302b','4d3b31'),('ae3525','d74426'),('bf8940','f7c75b'),('20302e','375556'),('cc6433','e8974b')])]
def ball(a,p,r,m,ang=0,segs=14,l=9):
    pts=[];fs=[];rx,ry,rz=r
    for j in range(l+1):
        e=pi*(j/l-.5)
        for i in range(segs):
            q=i*2*pi/segs;xx=rx*cos(e)*cos(q);yy=ry*cos(e)*sin(q);zz=rz*sin(e)
            pts.append((p[0]+xx*cos(ang)-zz*sin(ang),p[1]+yy,p[2]+xx*sin(ang)+zz*cos(ang)))
    for j in range(l):
        for i in range(segs):
            k=j*segs+i;h0=j*segs+(i+1)%segs;fs.append((k,h0,h0+segs,k+segs))
    a.add(pts,fs,m)
def seg(a,m,p,q,r,R=None):rodgeo(a,p,q,r,R,12,m)
def goat(idx,x,y,angle):
    a=Batch();cl=0 if idx==1 else 1;mask=3 if idx==1 else 2
    def b(x,y,z,dx,dy,dz,c=cl,an=0):ball(a,(x,y,z),(dx,dy,dz),c,an,20,12)
    b(0,0,.588,.445,.163,.207)
    b(-.247,0,.59,.21,.169,.22);b(.245,0,.592,.179,.15,.2)
    b(.308,0,.792,.267,.122,.137,cl,1.12)
    b(.407,0,.854,.215,.099,.101,mask,.99)
    b(.488,0,1.012,.15,.12,.131,mask,-.29)
    b(.584,0,.957,.141,.088,.082,mask,-.54)
    b(.676,0,.905,.055,.07,.04,6,-.36)
    b(.603,0,.907,.097,.063,.053,cl,-.49)
    b(.565,0,1.031,.138,.023,.06,0,-.59)
    seg(a,cl,(.614,0,.872),(.565,0,.753),.032,.005)
    for side in (-1,1):
        d=side*.105
        seg(a,cl,(.433,d*.65,1.05),(.391,d*2.21,.953),.046,.023)
        seg(a,mask,(.443,d*.65,1.052),(.385,d*2.33,.92),.038,.011)
        b(.537,d,1.032,.026,.013,.019,1)
        b(.54,d*1.09,1.032,.019,.009,.0085,2)
        b(.546,d*1.17,1.035,.003,.003,.003,0)
        b(.713,d*.39,.913,.011,.005,.007,2)
        p=(.448,d*.60,1.105)
        for j in range(9):
            v=(j+1)/9
            q=(.448-.184*v**1.6,d*(.60+.57*v),1.105+.183*sin(v*1.81))
            seg(a,5,p,q,.033-.003*j,.03-.003*j);p=q
        for t in (-1,1):
            x0=.276*t; f=side*.043*t
            x1=x0+(-.093 if t<0 else -.011)+f; x2=x1+.032
            b(x0,d,.491,.118 if t<0 else .072,.067,.181,cl,.27 if t<0 else 0)
            seg(a,cl,(x0,d,.478),(x1,d,.244),.073 if t<0 else .056,.029)
            b(x1,d,.251,.037,.031,.043,cl)
            seg(a,cl,(x1,d,.241),(x2,d,.065),.027,.02)
            for e in (-.012,.012):b(x2+.013,d+e,.036,.044,.016,.034,6,-.28)
    b(-.469,0,.733,.106,.035,.039,cl,-.94)
    seg(a,4,(.293,0,.747),(.316,0,.799),.143,.137)
    b(.405,0,.68,.031,.027,.054,8)
    o=a.end('Cabra • %02d'%idx,fur,smooth=True,origin=(0,0,0))
    o.location=V((x,y,-.145));o.rotation_euler[2]=-radians(angle)
goat(1,22.49,39.12,132);goat(2,23.9,40.53,207)
# Ninhos, poleiros e rampa de entrada
for j in range(9):
    x=26.62+.418*j
    cb('Ninho • divisória',deck,x,-6.62,.52,.027,.601,.52)
    cb('Ninho • cama de palha',fur[1],x+.19,-6.61,.322,.389,.532,.093,.026)
cb('Ninhos | peitoril',oak,28.5,-6.30,.339,3.84,.045,.157)
for y in (-5.09,-5.71):
    rod('Poleiro',wood,(26.54,y,.868),(30.47,y,.868),.034)
    for x in (26.56,30.434):cyl('Suporte de poleiro',wood,x,y,.25,.60,.026)
bar('Rampa do galinheiro',wood,(27.63,-4.04,.236),(27.63,-2.8,-.134),.658,.049)
for i in range(8):cb('Sarrafo da rampa',oak,27.63,-4+i*.149,.264-.045*i,.642,.041,.033,.005)
for x,y in [(22.8,.19),(26.55,4.73),(30.66,.9),(31.55,8.72)]:
    cyl('Bebedouro • bacia',fur[7],x,y,-.145,.063,.204)
    cyl('Bebedouro • cúpula',white,x,y,-.081,.234,.138,.084)
for k in range(40):
    a=Batch();cl=pick([0,0,1,3,3,3,4,6,10]);tail=9 if cl!=0 else pick([0,2]); peck=k%3==1
    def bb(x,y,z,dx,dy,dz,m=cl,t=0):ball(a,(x,y,z),(dx,dy,dz),m,t,12,7)
    bb(0,0,.222,.178,.11,.117,cl,-.105)
    for s in [-1,1]:
        bb(-.041,s*.076,.239,.135,.04,.084,cl,-.10)
        bb(-.005,s*.044,.15,.054,.035,.064)
        seg(a,8,(0,s*.044,.122),(-.026,s*.046,.082),.013,.009)
        seg(a,8,(-.026,s*.046,.082),(.006,s*.046,.018),.009,.006)
        for u in range(3):seg(a,8,(.006,s*.046,.018),(.067,s*.046+.021*(u-1),.006),.005,.003)
    for i in range(7):bb(-.167,(i-3)*.015,.308,.093,.019,.024,tail,-.986+abs(i-3)*.176)
    if peck:
        u=.218;v=.092;bb(.138,0,.171,.132,.063,.066,cl,-.73)
    else:
        u=.134;v=.408;bb(.108,0,.317,.14,.065,.071,cl,1.15)
    bb(u,0,v,.059,.046,.054)
    for s in [-1,1]:
        bb(u+.016,s*.041,v+.008,.009,.005,.009,2)
        bb(u+.044,s*.012,v-.049,.015,.01,.028,7)
    for i in range(4):bb(u-.034+.017*i,0,v+.047,.015,.008,.029-.006*abs(i-2),7)
    seg(a,8,(u+.04,0,v-.011),(u+.094,0,v-(.07 if peck else .023)),.023,.002)
    o=a.end('Galinha caipira • %02d'%(k+1),fur,smooth=True,origin=(0,0,0))
    x=21.98+(k%5)*1.24+7.5*(k//20)+U(-.41,.41);y=-1.85+((k//5)%4)*3.76+U(-.92,.92)
    if k<5:x,y=[(27.91,-1.71),(26.93,-.94),(27.83,-.22),(27.12,-1.66),(26.25,-1.53)][k]
    o.location=V((x,y,-.146));o.rotation_euler.z=U(.02,6.27);o.scale=(U(.89,1.06),)*3
take('O piquete das cabras',(20.36,43.11,.86),(20.92,42.66,.84),(23.04,39.81,.48),33,(23.43,39.72,.48))
take('O galinheiro',(25.65,2.5,.94),(26.57,1.98,.72),(27.76,-2.44,.54),26,(27.98,-2.46,.42))
take('O gradil junto à mata',(-14.68,-16.98,1.37),(-11.17,-17.11,1.54),(-6.99,-19.83,1.02),25,(-3.88,-19.89,1.08))
take('A casa e a varanda',(-13.24,29.66,5.55),(-8.62,26.06,3.92),(3.9,11.6,3.08),26,(4.56,11.67,2.47))
note('Animais')
lightAt('Gradil | luz filtrada',(-9,-16.93,3.31),(-8,-19.74,1.11),616,5.63,I,color=(1,.91,.76))
lightAt('Gradil | luz filtrada',(-3,-16.46,3.29),(-3,-19.79,1.05),480,5.63,I,color=(1,.91,.76))
# Remover exatamente os módulos antigos, inclusive ferragens, mantendo as bancadas
for o in list(sc.objects):
    if o.name.startswith(('Marcenaria • módulos','Roupa • closet','Arara | inox','Prateleira','Porta • correr')):drop(o);continue
    if re.match(r'^Puxador(\.\d+)?$',o.name) and o.data.materials[0]==frame:
        x,y,z=V(o.location)
        if z<0 or y<6 or 7<x<8:drop(o)
# Deslocar somente a janela do Q2 preservando o tamanho e o peitoril
C=next(c for c in T.children if c.name.startswith('T 02'))
for o in list(C.objects):
    if o.name.startswith(('Sul • fundos | junta','Sul • fundos | fiadas')):drop(o)
    elif (o.name.startswith('Sul • fundos') or o.name.startswith('Fecho')) and o.location.x>8 and abs(o.location.y)<.17:o.location.x+=.65
wall('Sul • fundos','X',-.075,0,11.7,0,2.95,[(2.9,4.1,1.42,2.27),(8.85,10.25,.98,2.27)])
# Conversão das passagens de correr em folhas recolhidas
for o in list(sc.objects):
    if not ('| folha' in o.name or '| puxador' in o.name):continue
    if o.name.startswith('Q1 • banho e closet') and o.location.x>2.5:
        drop(o)
    elif o.name.startswith(('Banho • closet','Closet • quarto')):
        delta=.804 if o.name.startswith('Banho') else .805
        o.location.x-=delta
        o.location.y+=-.023 if o.name.startswith('Banho') else -.132
# Conteúdo, sem portas, alojado na alvenaria
creme=material('15  Alvenaria rebocada | cal clara','c9c3b6',.63,0,('e3dfd5',3,.0011,81))
ip=material('15  Carvalho mel | encaixes','935930',.41,0,('d2a165',2.4,.00055,35,(.65,11,6)),.145)
wool=material('15  Trama de lã | noite','29313b',.87,0,('4d5359',22,.00141,162))
emb=material('15  Linho rústico | caixa','8f805f',.88,0,('cbbb94',14,.0011,100))
amber=material('15  Fita | led difuso','ffe3b7',.33,glow=4.6)
def openrail(n,D,ah,bh,c,d,z,sign,slots=3,H=2.31):
    def shelfbox(name,m,a,b,i,j,k,h0,bev=.003):
        return box(n+' • '+name,m,*span(D,a,b,i,j),z+k,z+h0,bev)
    g=d if sign>0 else c
    def face(pos):return g-sign*pos
    def ps(u,v,w):return (u,v,z+w) if D=='X' else (v,u,z+w)
    shelfbox('soco de alvenaria',creme,ah,bh,c,d,0,.105,.009)
    shelfbox('cinta de alvenaria',creme,ah,bh,c,d,H-.086,H,.008)
    step=(bh-ah-.08)/slots
    for j in range(slots+1):
        x=ah+.04+step*j
        shelfbox('montante de alvenaria',creme,x-.04,x+.04,c,d,.103,H-.086,.006)
    for j in range(slots):
        a=ah+.08+j*step;b=a+step-.08;w=b-a
        for e in (.108,1.882):shelfbox('tampo interno',ip,a,b,c+.014,d-.014,e,e+.03,.004)
        shelfbox('luz de nicho',amber,a+.026,b-.026,*sorted((face(.036),face(.058))),1.866,1.881)
        if j%3==0:
            for i in range(1,5):
                e=.108+i*.355
                shelfbox('prateleira interna',ip,a,b,c+.013,d-.013,e,e+.028)
                for k in range(random.randrange(1,4)):
                    m=pick([linen,white,slate,sage,wool])
                    u=(a+b)/2+U(-.019,.019);r=min(.187,w*.38)
                    shelfbox('roupa dobrada',m,u-r,u+r,c+.075,d-.061,e+.032+.068*k,e+.104+.068*k,.025)
        else:
            for i in range(2):
                e=.15+i*.203
                shelfbox('gaveta interna',ip,a+.008,b-.008,c+.05,d-.05,e,e+.193,.006)
                shelfbox('cava',gran,a+w*.32,b-w*.32,*sorted((face(.044),face(.0499))),e+.148,e+.164,.003)
            shelfbox('base da arara',ip,a,b,c+.01,d-.01,.562,.588)
            rod(n+' • cabideiro',brass,ps(a,(c+d)/2,1.746),ps(b,(c+d)/2,1.746),.014)
            for k in range(7):
                v=a+w*(k+1)/8;mid=(c+d)/2
                pipe(n+' • gancho',brass,[ps(v,mid+.022,1.74),ps(v,mid+.012,1.77),ps(v,mid-.017,1.76),ps(v,mid,1.666)],.004)
                m=pick([white,linen,sage,slate,wool,ochre,linen])
                for sg in (-1,1):
                    bar(n+' • ombro',m,ps(v,mid,1.657),ps(v,mid+sg*.195,1.571),.041,.051,.011)
                shelfbox('roupa',m,v-.023,v+.023,mid-.199,mid+.199,U(.675,.94),1.59,.019)
        if w>.51:
            shelfbox('caixa em tecido',emb,a+.041,b-.041,c+.067,d-.067,1.915,2.131,.015)
            shelfbox('puxador da caixa',deck,(a+b)/2-.074,(a+b)/2+.074,*sorted((face(.06),face(.067))),2.024,2.048)
def slide(n,t,a,b,z,recess,wallside=1):
    center=recess+(b-a)/2
    cb(n+' • trilho',iron,t+wallside*.02,(min(a,recess)+max(b,recess+b-a))/2,z+2.186,.052,max(b,recess+b-a)-min(a,recess),.041,.004)
    cb(n+' • folha recolhida',wood,t+wallside*.038,center,z+1.071,.042,b-a-.005,2.115,.009)
    cb(n+' • cava',brass,t+wallside*.061,center+.30*(1 if a>recess else -1),z+1.065,.008,.034,.22,.003)
col('T 12   •   Closets de alvenaria | Q1, Q2 e Q3',T)
# Q1, janela livre com bancada baixa e arara na lateral
cb('Q1 • porta recolhida',wood,3.891,1.817,1.046,.743,.042,2.065,.007)
cb('Q1 • porta recolhida | sobreposta',wood,3.865,1.903,1.046,.743,.042,2.065,.007)
cb('Q1 • puxador',brass,3.535,1.933,1.016,.025,.023,.221,.006)
openrail('Q1','Y',.174,1.78,3.94,4.495,0,-1,2)
for a in (2.60,3.244,3.90):cb('Q1 • alvenaria sob janela',creme,a,.222,.498,.074,.426,.996,.005)
for i in range(4):box('Q1 • sapateira',ip,2.569,3.932,.014,.43,.089+i*.286,.119+i*.286,.004)
cb('Q1 • tampo',creme,3.244,.225,1.036,1.382,.45,.079,.005)
for a,b,i,u,v,rc in [(0,3.25,'Q2',2.15,3.07,1.2),(5.56,7.75,'Q3',5.754,6.674,6.722)]:
    wall(i+' • closet | acesso','Y',8.64,a,b,0,2.75,[(u,v,0,2.15)],None,.12)
    end=b if i=='Q2' else a
    wall(i+' • retorno','X',end,7.1,8.58,0,2.75,d=.12)
    slide(i+' • closet',8.70,u,v,0,rc)
    openrail(i,'Y',a+.085,b-.085,7.10,7.65,0,1,4 if i=='Q2' else 3)
    lamp(i+' • quarto',10.15,(a+b)/2,2.55,136,1.56)
    lamp(i+' • closet',8.13,(a+b)/2,2.59,64,.91)
    cb(i+' • rasgo de luz',amber,8.116,(a+b)/2,2.719,.053,b-a-.45,.046,.005)
lamp('Q1 • closet',3.193,.916,2.52,67,.931)
col('M 08   •   Closet de passagem | suíte master',M)
openrail('Suíte | banho','X',.535,3.501,3.754,4.304,zM,1,4)
openrail('Suíte | quarto','X',.535,3.501,5.446,5.996,zM,-1,4)
openrail('Suíte | cabeceira','Y',3.761,5.99,.008,.535,zM,1,3)
openrail('Rouparia','X',8.948,11.68,6.06,6.573,zM,1,4)
lamp('Closet • topo',2.14,4.875,5.69,166,2.26)
lamp('Suíte • cama',2.39,8.31,5.029,204,2.62)
# prateleiras maciças de alvenaria, lisas e sem portas
def masonry(n,D,a,b,c,d,z,H,N,ns,m=creme):
    ct=.094;dx=(b-a-ct)/N;dh=(H-.146)/ns
    for j in range(N+1):
        u=a+j*dx
        box(n+' | pilarete',m,*span(D,u,u+ct,c,d),z,z+H,.006)
    for j in range(ns+1):
        e=.067+dh*j
        box(n+' | prateleira de alvenaria',m,*span(D,a,b,c,d),z+e,z+e+.079,.007)
    return dx,dh
col('T 13   •   Despensa de alvenaria | 4,50 × 0,60',T)
dx,dh=masonry('Despensa','X',.016,4.484,5.369,5.947,0,2.471,4,5,micro)
food=[material('15  Mantimentos • %02d'%i,c,.67,0,('e1c591',44,.001,105)) for i,c in enumerate(('a37142','e6d1a9','756e46','8c422e','64372a','baa971'))]
for j in range(4):
    x=.11+dx*j
    for k in range(5):
        z=.147+dh*k
        if (j+k)%4==0 or k==0:
            for t in range(2):
                a=x+.238+t*.486
                cb('Cesto • trama',emb,a,5.68,z+.139,.427,.419,.276,.034)
                cb('Cesto • arremate',deck,a,5.68,z+.264,.438,.43,.021,.01)
                cb('Cesto • alça',gran,a,5.89,z+.18,.127,.024,.035,.012)
        elif (j+k)%4==1:
            for t in range(3):
                for g in range(4):
                    cyl('Tigelas • faiança',pick([cer,cer,sage]),x+.172+.327*t,5.707,z+.036*g,.095,.085,.143)
        else:
            for t in range(5):
                r=.079;h0=U(.188,.306);xx=x+.106+t*.191
                cyl('Mantimentos',pick(food),xx,5.768,z,h0-.017,.073)
                cyl('Pote • vidro',clear,xx,5.768,z,h0,r)
                cyl('Pote • tampa',pick([gran,oak,brass]),xx,5.768,z+h0,.034,r+.003)
                cb('Pote • etiqueta',linen,xx,5.844,z+h0*.55,.07,.008,.046,.003)
for x in (.562,1.662,2.758,3.856):
    cb('Despensa • luz indireta',amber,x,5.883,2.38,.97,.034,.018)
lightAt('Despensa • luz ampla',(2.33,6.943,2.414),(2.18,5.55,1.11),91,2.08,I)
col('S 05   •   Estantes maciças | garagem, oficina e depósito',B)
masonry('Garagem','Y',.04+11,16.90,.015,.612,zB,2.10,5,4,con)
masonry('Depósito sul','X',7.222,11.067,.028,.51,zB,1.48,4,3,con)
masonry('Depósito oeste','Y',.645,5.062,11.118,11.686,zB,1.48,4,3,con)
masonry('Oficina','X',8.65,11.13,5.359,5.924,zB,2.01,3,4,con)
masonry('Rebaixo da escada','X',5.916,6.866,2.64,3.263,zB,1.78,1,4,con)
for j in range(5):
    for k in (0,1,2):
        if (j+k)%3==1:continue
        center=11.66+j*1.151;z=zB+.147+.4885*k
        if (j+k)%3==2:
            for g in range(3):
                y=center-.259+g*.261
                cyl('Lata de tinta',silver,.328,y,z,.267,.114)
                cyl('Tinta • rótulo',pick([slate,ochre,sage]),.328,y,z+.047,.167,.115)
        else:
            cb('Maleta de ferramentas',slate,.339,center,z+.115,.388,.671,.226,.027)
            cb('Maleta • fecho',iron,.534,center,z+.127,.022,.66,.031,.008)
            for t in (-1,1):cb('Maleta • trava',brass,.547,center+t*.232,z+.124,.018,.058,.073,.004)
for y in (11.91,14.01,16.12):
    cb('Garagem • luminária',amber,1.61,y,-.414,.102,1.39,.055,.013)
    lamp('Garagem • difusa',1.64,y,-.618,121,1.36,(1,.91,.77))
lamp('Garagem | circulação',4.25,13.61,-.635,203,2.694,(1,.91,.8))
lamp('Depósito',9.36,2.74,-.723,223,2.61)
note('Alvenaria e marcenaria')
col('M 09   •   Sala de vídeo | projeção e acústica',M)
pano=material('16  Feltro acústico • chumbo','2d3438',.92,0,('4d5152',26,.0014,174))
ripa=material('16  Carvalho defumado • ripas','543424',.51,0,('986139',3,.0006,54,(8,6,.5)))
# painéis e parede de projeção
for x in (7.26,11.54):
    for y in ([1.46,3.38] if x<9 else [2.39,4.06,5.27]):
        cb('Vídeo | painel fonoabsorvente',pano,x,y,4.45,.1,.986,2.38,.045)
        for i in range(14):cb('Vídeo | nervura',ripa,x+(.056 if x<9 else -.056),y-.45+i*.069,4.45,.023,.034,2.30,.006)
        cb('Vídeo | arandela',iron,x+(.11 if x<9 else -.11),y,4.71,.119,.098,.537,.017)
        cb('Vídeo | facho',amber,x+(.17 if x<9 else -.17),y,4.71,.018,.051,.42,.007)
        lightAt('Vídeo | banho de luz',(x+(.22 if x<9 else -.22),y,4.66),(x,y,4.32),13,.47,I,color=(1,.57,.24))
cb('Vídeo | contrafundo',pano,9.4,.017,4.607,4.345,.041,2.62,.018)
cb('Vídeo | móvel baixo',ripa,9.4,.255,3.207,3.485,.461,.286,.012)
cb('Vídeo | receiver',iron,9.4,.264,3.419,.656,.343,.124,.012)
rod('Vídeo | seletor',inox,(9.643,.425,3.422),(9.643,.45,3.422),.042)
for x in (8.37,10.43):cb('Vídeo | caixa central',wool,x,.249,3.474,.63,.288,.239,.026)
cb('Vídeo | tapete de lã',wool,9.4,2.66,2.97,3.952,2.95,.014,.006)
for j in range(3):cb('Vídeo | catálogo',pick([sage,linen,ochre]),9.71,2.64,3.36+j*.036,.303,.242,.036,.007)
cb('Vídeo | controle remoto',gran,9.03,2.618,3.351,.077,.219,.025,.012)
for j in range(3):
    for k in range(4):cb('Vídeo | tecla',silver,9.005+.025*j,2.589+.026*k,3.369,.015,.014,.008,.003)
# paisagem vetorial original no próprio plano de projeção
colors=['d69762','ecd4a9','bb7658','764956','544052','354051','1f3041','152630']
cine=[material('16  Projeção • %02d'%i,c,.83,glow=.62 if i>1 else 1.1) for i,c in enumerate(colors)]
cb('Filme • âmbar',cine[0],9.4,.11,4.6,3.655,.003,1.843)
rod('Filme • sol',cine[1],(9.98,.115,4.868),(9.98,.121,4.868),.346,k=80)
for j in range(6):
    pts=[]
    for i in range(76):
        x=7.573+3.654*i/75
        z=4.957-.192*j+.119*sin(x*3.5+2.71*j)+.034*sin(x*7+j)+.021*sin(x*14.4)+U(-.022,.022)
        pts.extend([(x,.124+j*.003,3.68),(x,.124+j*.003,z)])
    mesh('Filme • serras',pts,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(75)],cine[j+2])
lightAt('Vídeo | rebote da tela',(9.44,.555,4.61),(9.45,3.74,3.42),90,2.782,I,color=(1,.65,.40))
lamp('Vídeo | geral',9.28,3.52,5.84,184,2.957,(1,.779,.559))
lamp('Vídeo | aparador',9.3,1.52,5.964,98,2.13,(1,.798,.638))
# Enquadramentos à altura de quem percorre a casa
take('Varanda gourmet',(-5.47,11.68,1.59),(-3.24,10.451,1.57),(-1.58,5.16,1.42),24,(-1.77,4.76,1.38))
take('Salão e galeria',(10.739,16.102,1.61),(8.92,15.852,1.613),(4.01,11.79,1.809),18,(3.627,11.596,1.78),.042)
take('Cozinha e despensa',(4.148,9.043,1.626),(3.41,8.801,1.621),(2.073,5.75,1.20),16.82,(1.967,5.83,1.208))
take('Closet do quarto 1',(2.72,2.644,1.678),(3.166,2.161,1.606),(3.524,.748,1.426),15,(3.638,.718,1.248))
take('Quarto 2 e closet',(10.917,3.965,1.56),(10.178,3.726,1.533),(8.644,1.905,1.26),18,(8.081,1.982,1.276))
take('Closet do quarto 3',(9.84,5.93,1.521),(8.356,6.144,1.478),(7.64,6.292,1.273),16,(7.605,7.123,1.196))
take('Cinema no mezanino',(7.41,5.53,4.606),(8.546,5.442,4.59),(9.337,1.62,4.251),19,(9.369,1.107,4.352),.032)
take('Suíte master',(4.134,9.689,4.56),(3.726,9.344,4.498),(1.911,7.148,3.964),19,(1.72,7.067,4.047))
take('Closet da suíte',(4.311,4.867,4.486),(3.516,4.887,4.363),(.351,4.884,4.103),17,(.36,4.881,4.182))
take('Banho em microcimento',(3.348,3.008,4.599),(2.564,3.205,4.546),(1.575,.78,4.285),16,(1.523,.741,4.352))
take('Prateleiras da garagem',(7.152,16.762,-1.338),(5.67,15.844,-1.362),(1.65,12.802,-1.627),20,(.919,12.995,-1.622))
take('Oficina',(5.857,9.78,-1.358),(6.651,9.528,-1.409),(8.763,6.13,-1.594),17,(8.891,6.203,-1.593))
take('Escritório e visor do lago',(3.919,4.986,-1.44),(2.87,4.09,-1.435),(1.918,.371,-1.582),22,(1.978,.116,-1.518))
take('Lago e deck',(-3.995,-9.32,5.60),(-2.84,-9.005,5.03),(.96,.27,2.881),15.7,(1.06,.205,2.94),.037)
take('Vista do conjunto',(-14.98,32.57,14.42),(-21.34,40.98,21.36),(5.314,10.419,2.502),30,(6.74,11.953,2.286))
note('Interiores')

lamp('Q2 | circulação',8.265,3.869,2.53,32,1.04)
lamp('Q3 | circulação',8.659,4.912,2.56,32,.98)
