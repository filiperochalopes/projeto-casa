"""R14 • abrir a R13 original pelo Blender em segundo plano. Usa as funções da base R11."""
import bpy,json,sys,random,time,math
from math import *
from mathutils import Vector,Matrix
from pathlib import Path
root=Path(bpy.data.filepath).resolve().parent
src=root/'R11/Fontes'
W=Path(__file__).resolve().parent;out=W/'out' if W.name=='14' else W.parent/'Recriacao14'
assert bpy.app.background and len(bpy.data.scenes)==26
for sub in ['Fontes','Perspectivas']:(out/sub).mkdir(parents=True,exist_ok=True)
t0=time.time();random.seed(721);U=random.uniform;pick=random.choice
sc=next(s for s in bpy.data.scenes if s.name.startswith('01 '));bpy.context.window.scene=sc
assert 'R13' in sc.name
B,T,M,R,L,I,FX,LL,HS=list(sc.collection.children)[:9]
base=(src/'Base/casa.py').read_text().splitlines();defs=(src/'revisao.py').read_text().splitlines()
for a,b in [(16,40),(43,64)]:exec('\n'.join(defs[a-1:b]),globals())
def group(n):return next(g for g in bpy.data.collections if g.name.startswith(n+' '))
I=group('06');FX=group('07');L=group('05');tour=scene(8)
P=json.loads(((W/'base/Fontes' if W.name=='14' else W)/'R14.json').read_text())
A=P['agua'];E=A['excesso'];J=E['JC1'];E1=E['E1'];S1=E['S1']
cx,cy=J['centro'];rx,ry=J['raios_fundo'];RX,RY=J['raios_borda'];zb=J['z_fundo'];zt=J['z_borda'];zw=J['z_grelha'];rad=E['diametro_grafico_m']/2
random.seed(84)
teal=material('R14 | pluvial • verde', '068773',.47,.1)
clay=material('R14 | segurança • terracota','b46032',.5,.08)
bed=material('R14 | leito permeável','66462d',.94,0,('ad855c',4,.019,97))
slope=material('R14 | forração','466135',.89,0,('8e964a',2,.025,77))
lagoa=material('R14 | lâmina ilustrativa','52a39c',.18,.14,('97c8a8',1,.002,18))
rockmat=[material('R14 | pedra rolada',n,.93,0,('beb18f',6,.003,86)) for n in ['675e55','685843','847863','8b7b6b','9b9186','b0a390']]
fol=[material('R14 | folhas',n,.67) for n in ['29482c','57813d','728d41','a3a852','6e895f','425d42','456631','496947','ada556','224a34','cfb982','b47442','966b95','ebe4c6','b54830']]
# Recorte real do terreno. A área do gramado de jogos e as árvores existentes permanecem na mesma posição.
garden=col('L 19   •   JC1 | jardim de chuva',L)
def groundcut():
 for o in list(allnamed('Terreno • cota')):
    if round(-o.location.y,3) not in (21.15,27.625) or o.location.x>-8:continue
    x,X=o.location.x-o.dimensions.x/2,o.location.x+o.dimensions.x/2
    y,Y=-o.location.y-o.dimensions.y/2,-o.location.y+o.dimensions.y/2
    if X<cx+RX or x>cx-RX:continue
    drop(o)
    for a,b,c,d in [(x,cx-RX,y,Y),(cx+RX,X,y,Y),(cx-RX,cx+RX,y,cy-RY),(cx-RX,cx+RX,cy+RY,Y)]:
        c,d=max(c,y),min(d,Y)
        if b>a and d>c:plane('JC1 | relva original',grass,[(a,c,zt),(b,c,zt),(b,d,zt),(a,d,zt)])
groundcut()
def ring(a,b,z,shape=False,N=128):
    ans=[]
    for k in range(N):
        u=k*2*pi/N;v=1/max(abs(cos(u)),abs(sin(u))) if shape else 1
        ans.append((cx+v*a*cos(u),cy+v*b*sin(u),z))
    return ans
def strip(n,A,B,m):
    l=len(A);return mesh(n,A+B,[(i,i+l,(i+1)%l+l,(i+1)%l) for i in range(l)],m)
strip('JC1 | transição com o gramado',ring(RX,RY,zt),ring(RX,RY,zt,True),grass)
strip('JC1 | talude plantado',ring(rx,ry,zb),ring(RX,RY,zt),slope)
plane('JC1 | fundo drenante',bed,ring(rx,ry,zb))
def depth(x,y):
    a,b=0.,1.
    for k in range(13):
        t=(a+b)*.5
        if ((x-cx)/(rx+t*(RX-rx)))**2+((y-cy)/(ry+t*(RY-ry)))**2>1:a=t
        else:b=t
    return zb+(zt-zb)*a
# Eliminar apenas as touceiras soltas da relva na abertura
for o in list(sc.objects):
    x,y,z=V(o.location)
    if o.name.startswith(('Gramado • touceira','Capim •')) and ((x-cx)/RX)**2+((y-cy)/RY)**2<1.01:drop(o)
# Canos de seção vazada. As dimensões indicam o espaço ocupado no estudo.
works=col('L 20   •   E1 | extravasor e inspeções',L)
x0,y0,z0=E1[0];x1,y1,z1=E1[1];x2,y2,z2=E1[2]
def eixo(p):return Vector((p[0],p[1],p[2]+rad))
a,b,c=map(eixo,E1);vec=(c-a).normalized();side=Vector((-vec.y,vec.x,0)).normalized();up=vec.cross(side).normalized()
def tube(n,p,q,r,m,wall=.009,k=48):
    p,q=Vector(p),Vector(q);d=(q-p).normalized();v=d.orthogonal().normalized();w=d.cross(v);vv=[];ff0=[]
    for h,t in [(p,r),(p,r+wall),(q,r+wall),(q,r)]:
        vv.extend([tuple(h+t*(v*cos(j*2*pi/k)+w*sin(j*2*pi/k))) for j in range(k)])
    for i in range(4):
        j=(i+1)%4
        ff0.extend([(i*k+l,i*k+(l+1)%k,j*k+(l+1)%k,j*k+l) for l in range(k)])
    return mesh(n,vv,ff0,m)
def core(o,p,q,r):
    # Furação do reservatório e das caixas de inspeção no modelo
    ob=rod('ferramenta',con,p,q,r,k=48)
    mod=o.modifiers.new('Passagem de tubo','BOOLEAN');mod.operation='DIFFERENCE';mod.object=ob;mod.solver='EXACT'
    bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get();data=bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    o.modifiers.clear();o.data=data;drop(ob)
wallC=next(o for o in group('L 16').objects if 'C1 • 20000 L | parede' in o.name)
core(wallC,a-vec*.16,a+vec*.25,.087)
# Corrigir a altura da ligação da coleta junto à cisterna, sem alterar a projeção
h=next(o for o in group('L 16').objects if o.name.startswith('calha | percurso'))
for j,pt in enumerate(h.data.splines[0].points):
    if j>0:pt.co.z=-.335-j*.006
# O nível máximo indica a soleira, não o topo do diâmetro do tubo
for o in group('L 16').objects:
    if o.name.startswith('C1 • 20000 L | nível') and o.location.z>-.7:o.location.z=z0-.0215
def hatch(n,x,y,bot,top,rr,mtl,grid=False):
    piece=tube(n+' | parede',(x,y,bot),(x,y,top-.038),rr,con,.042)
    cyl(n+' | fundo',con,x,y,bot-.035,.039,rr+.042,k=48)
    tube(n+' | aro',(x,y,top-.042),(x,y,top),rr-.02,steel,.071)
    if not grid:
        cyl(n+' | tampa de inspeção',mtl,x,y,top-.033,.033,rr-.016,k=48)
        for k in [-1,1]:cb(n+' | encaixe da chave',steel,x+k*.123,y,top,.046,.016,.005,.002)
    else:
        for k in range(-6,7):
            u=k*.032;dh=sqrt((rr-.008)**2-u**2)
            cb(n+' | grelha',steel,x+u,y,top-.011,.015,dh*2,.022,.002)
    return piece
cp=hatch('CP1',x1,y1,-.562,zt+.018,.245,teal)
core(cp,b-vec*.42,b+vec*.42,.086)
e1=tube('E1 | C1 até CP1',a-vec*.052,b-vec*.236,rad,teal)
e1['Nota']='Ladrão gravitário. Soleira −0,46 m. Verificar vazão, recobrimento, retorno e estrutura.'
tube('E1 | CP1 até dissipador',b+vec*.236,c,rad,teal)
tube('E1 | vedação',a+vec*.09,a+vec*.174,.084,steel,.02)
tube('E1 | bocal de saída',c-vec*.21,c,.084,dark,.028)
for k in range(-7,8):
    f=k*.0099;g=sqrt(rad**2-f*f)
    for m,t in [(side,up),(up,side)]:
        rod('E1 | tela removível',inox,c+m*f+t*g,c+m*f-t*g,.00088,k=6)
# CP2 é o limite do traçado. A jusante, só após levantamento.
safe=col('L 21   •   S1 | segurança até CP2',L)
u,v=map(eixo,S1);dir2=(v-u).normalized()
r0=hatch('S1',*S1[0][:2],-1.156,zw,.227,steel,True)
r1=hatch('CP2',*S1[1][:2],-1.226,zt+.018,.26,clay)
core(r0,u+dir2*.1,u+dir2*.37,.086);core(r1,v-dir2*.38,v-dir2*.11,.086)
s1=tube('S1 | coletor secundário',u+dir2*.22,v-dir2*.253,rad,clay)
s1['Destino']=E['CP2']
# Fundo de seixos, dissipador e uma faixa de vegetação baixa
C=garden
def cobble(bat,x,y,z,s):
    k=7;t=U(0,pi);h=U(.49,.91)*s
    vs=[]
    for zz,rr in [(-.49,.75),(.05,1),(.58,.67),(.68,.29)]:
        for i in range(k):
            a=i*2*pi/k;r=rr*U(.88,1.08)
            vs.append((x+r*(s*cos(a)*cos(t)-h*sin(a)*sin(t)),y+r*(s*cos(a)*sin(t)+h*sin(a)*cos(t)),z+s*zz*U(.83,1.14)))
    f=[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for i in range(k) for j in range(3)]
    bat.add(vs,f+[tuple(range(3*k,4*k))],random.randrange(len(rockmat)))
bat=Batch()
for i in range(1780):
    t=U(0,2*pi);r=U(0,1)**.5;X=cx+1.48*cos(t)*r;Y=cy+2.795*sin(t)*r
    if hypot(X-u.x,Y-u.y)>.31:cobble(bat,X,Y,depth(X,Y)+.005,U(.032,.075))
for i in range(154):
    l=U(-.46,1.35);s=U(-.63,.63);X,Y,Z=c+vec*l+side*s
    if l<.1 and abs(s)<.2:continue
    cobble(bat,X,Y,depth(X,Y)+.021,U(.055,.147))
for i in range(34):
    t=U(0,2*pi);x=cx+1.78*cos(t);y=cy+3.13*sin(t)
    if hypot(x-u.x,y-u.y)>.49 and hypot(x-c.x,y-c.y)>.44:cobble(bat,x,y,depth(x,y)+.013,U(.10,.23))
bat.end('JC1 | leito de seixos e dissipador',rockmat,smooth=True)
planting=col('L 22   •   JC1 | maciços ornamentais',L)
bat=Batch()
def tuft(x,y,z,H,broad,k):
    for l in range(19 if broad else 25):
        a=l*2.4+U(-.28,.28);dx=cos(a);dy=sin(a);h=H*U(.54,1.3)
        R=U(.29,.84)*h;w=h*U(.041,.092) if broad else h*U(.012,.032)
        vv=[];ff=[]
        for i in range(6):
            t=i/5;ww=w*(.025+sin(t*pi)**.73);d=R*t**1.6
            xx=x+d*dx;yy=y+d*dy;zz=z+h*(t*(1.28 if broad else 1.67)-t**3*(.36 if broad else .94))
            vv.extend([(xx+dy*ww,yy-dx*ww,zz),(xx,yy,zz+ww*.28),(xx-dy*ww,yy+dx*ww,zz)])
            if i:
                j=i*3;ff.extend([(j-3,j-2,j+1,j),(j-2,j-1,j+2,j+1)])
        bat.add(vv,ff,pick(k))
    if broad or random.random()<.75:return
    for l in range(5):
        a=U(0,2*pi);dx=.17*H*cos(a);dy=.17*H*sin(a);p=(x+dx,y+dy,z+U(1.07,1.54)*H)
        rodgeo(bat,(x,y,z),p,.003,.002,5,3)
        rodgeo(bat,p,(p[0]+dx*.51,p[1]+dy*.51,p[2]+H*.246),.013,.004,6,pick((10,11,12,13)))
for j in range(270):
    a=U(0,2*pi);t=U(.08,.995)
    x=cx+(rx+t*(RX-rx))*cos(a);y=cy+(ry+t*(RY-ry))*sin(a)
    if hypot(x-c.x,y-c.y)<.69 or hypot(x-u.x,y-u.y)<.70:continue
    k=int(2*sin(3*a)+4*t+4)%4
    tuft(x,y,depth(x,y)-.065,U(.26,.55) if k!=0 else U(.43,.75),k==0,[(0,1,6,9),(1,3,8,2),(4,6,7),(0,5,7)][k])
bat.end('JC1 | forrações e gramíneas de brejo',fol,smooth=True)

# A mesma geometria atende a implantação e o passeio. A lâmina temporária só aparece na cena 27.
lightAt('Borda do pomar | luz difusa',(-15.4,24.7,5.2),(-15,24,-.62),780,6.7,I,color=(1,.96,.845))
exec('\n'.join(defs[289:299]),globals())
sc.frame_end=52;FX.name='07   /   Câmeras fixas | 1 a 52'
fcam(51,'Jardim de chuva | borda do pomar',(-10.98,30.17,4.12),(-15.75,24.55,-.514),19,.041)
fcam(52,'Jardim de chuva | entrada protegida',(-15.802,24.007,.202),(-14.18,22.607,-.51),32,.03)
rain=variant('27   •   JC1 | chuva na cota da grelha',list(sc.collection.children))
rain.camera=cams[51]
wetgroup=col('27   /   JC1 | lâmina de referência',rain.collection)
plane('JC1 | nível temporário ilustrativo',lagoa,ring(rx+.50,ry+.50,zw-.002))
rain['Leitura']='Lâmina de 15 cm, só para leitura. Sem simulação de vazão.'
sec=variant('28   •   E1 | extravasor e caminho de segurança',[works,safe])
sec.world=scene(14).world
C=col('28   /   Trajeto gravitário | vista aberta',sec.collection)
for o in group('L 16').objects:
    if o.name.startswith(('C1 • 20000 L | base','B2 •','B2 | anel','B2 | tampa','B2 | coluna','B2 | união','B2 | boia')):C.objects.link(o)
tx,ty,tr,_=A['C1']
bot=-.46-20/(pi*tr**2)
def meia(start,end):
    vs=Batch()
    for j in range(72):
        t=start+(end-start)*j/72;u=t+(end-start)/72
        vs.add([(tx+r*cos(l),ty+r*sin(l),z) for z in [bot,-.265] for r,l in [(tr,t),(tr+.092,t),(tr+.092,u),(tr,u)]],ff)
    o=vs.end('C1 | setor em corte',con)
    core(o,eixo(E1[0])-vec*.15,eixo(E1[0])+vec*.20,.087)
meia(-.48,3.01)
cyl('C1 | volume de leitura',teal,tx,ty,bot+.009,.743,tr-.025,k=96)
for r in [tr-.005,tr+.095]:
    pipe('C1 | limite',teal,[(tx+r*cos(i*pi/60),ty+r*sin(i*pi/60),-.46) for i in range(121)],.019)
for z in [-.87,-1.69,-2.51]:
    pipe('C1 | textura da parede',stone,[(tx+tr*cos(t),ty+tr*sin(t),z) for t in [-.48+3.49*i/84 for i in range(85)]],.012)
box('Estúdio | fundo de corte',white,-47,25,-11,60,-3.51,-3.43)
# Vista técnica sem solo, com apenas o talude oposto e curvas de nível
for i,z in enumerate([zb,zw,zt]):
    dr=(z-zb)/.30;p=ring(rx+dr,ry+dr,z)
    pipe('JC1 | curva de nível',teal if i==1 else slope,p+p[:1],.024)
strip('JC1 | talude em corte',ring(rx,ry,zb)[:42],ring(RX,RY,zt)[:42],slope)
for o in garden.objects:
    if 'leito de seixos' in o.name or 'fundo drenante' in o.name:C.objects.link(o)
for x,y in [(x1,y1),S1[1][:2]]:
    cyl('Apoio | CP',con,x,y,-3.42,.12,.39)
for p,q,m in [(eixo(E1[0]),eixo(E1[1]),teal),(eixo(E1[1]),eixo(E1[2]),teal),(u,v,clay)]:
    for j in [0.33,.68]:
        d=(q-p).normalized();k=p.lerp(q,j);rod('Fluxo | sentido',m,k-d*.15,k+d*.21,.176,.039,k=24)
sec.camera=camera('E1 | do reservatório à jusante',(-31.55,-3.27,17.95),(-10.14,21.54,-.99),sec.collection,scale=26.35)
lightAt('Corte | céu',(-14,9,13),(-9,22,-1),2280,11,sec.collection)
lightAt('Corte | luz de recorte',(-1,24,10),(-7,20,-1),2100,9,sec.collection)
# Identificação apenas na cena de estudo
ink=material('R14 | legenda','163534',.87)
for n,label,p,z in [('C1','C1   /   20.000 L',(-2.4,13,-.22),2.16),('CP1','CP1',(-8.3,17.8,-.12),1.15),('JC1','JC1   /   JARDIM',(-15.5,24.7,-.69),3.22),('CP2','CP2 *',(-16.7,29.9,-.11),1.34)]:
    pipe('Indicação '+n,ink,[p,(*p[:2],z-.26)],.013)
    t=bpy.data.curves.new(n,'FONT');t.body=label;t.align_x='CENTER';t.align_y='CENTER';t.size=.41;t.extrude=.003;t.materials.append(ink)
    o=obj('Legenda | '+n,t,(*p[:2],z));o.rotation_euler=sec.camera.rotation_euler
C=col('14   /   E1 | saída independente',scene(14).collection)
meia(2.22,pi+.139)

a=eixo(E1[0])
tube('E1 | saída da cisterna em corte',a-vec*.052,a+vec*1.148,rad,teal)
tube('E1 | anel de inspeção em corte',a+vec*.077,a+vec*.18,.084,inox,.017)
for j in range(3):
    t=.42+j*.263
    tube('E1 | sentido',a+vec*t,a+vec*(t+.029),.084,brass,.006)
sc.name='01   •   R14 PRINCIPAL | Social + Suíte 3 | 52 vistas'
sc['Estudo']='Casa de sítio • Bahia • R14'
sc['Água']='C1 → E1 → CP1 → JC1 → S1 → CP2. Consultar folhas 19 e 20. Cotas e receptor final pendentes.'
sc['Visita']='08 • câmera única • 34 trechos'
# Recriação do passeio R13 e inclusão da visita curta ao jardim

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
shots[9]=('Cozinha | despensa fechada',(4.157,9.265,1.589),(3.671,9.018,1.582),(1.551,7.469,1.206),15.1,(1.882,6.884,1.283),.042)
take('Dentro da despensa',(4.269,6.504,1.532),(3.172,6.413,1.53),(2.089,5.82,1.252),15.42,(1.64,5.725,1.34),.012)
take('Lago | fundos',(-6.573,-10.86,1.675),(-5.065,-10.923,1.68),(.418,-1.502,1.768),22.8,(.371,-2.915,1.471),.06)
take('Horta e varanda',(-11.551,11.15,1.781),(-9.15,11.205,1.66),(-4.019,5.232,.913),20,(-3.74,5.175,1.25),.05)
take('Jardim de chuva',(-18.902,29.397,2.6),(-18.224,28.438,1.759),(-15.66,24.1,.07),21,(-15.478,24.319,-.286),.028)
exec('\n'.join(defs[400:423]).replace('28,26,22','28,37,26,22').replace('24,10,8','24,10,34,8').replace('20,21,27','20,21,35,36,27').replace('12,13,14,15,16,25','12,29,13,30,31,32,14,15,33,16,25'),globals())
print(toc,flush=True)


geo=json.loads((root/'Fontes/geometria.json').read_text())
geo.update(passeio=toc,cenas={s.name[:2]:s.name.split('•')[-1].strip() for s in bpy.data.scenes},fotos={str(t.frame):t.camera.name.split('•')[-1].strip() for t in sc.timeline_markers})
assert len(toc)==34 and len(geo['fotos'])==52
(out/'Fontes/geometria.json').write_text(json.dumps(geo,ensure_ascii=False,indent=2))
for s in bpy.data.scenes:s.use_fake_user=True
bpy.context.window.scene=sc;sc.frame_set(45);sc.camera=cams[45]
for screen in bpy.data.screens:
    for ar in screen.areas:
        if ar.type=='VIEW_3D':
            sp=ar.spaces.active;sp.use_local_camera=False;sp.camera=sc.camera;sp.clip_end=700
            sp.overlay.show_overlays=False;sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
            sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=6
bpy.context.view_layer.update()
for tx in bpy.data.texts:
    if 'LEIA-ME' in tx.name:
        tx.clear();tx.name='LEIA-ME • R14'
        tx.write('CASA DE SÍTIO     /     R14     •     Estudo preliminar em metros\n\n')
        tx.write('Use o seletor de cenas. Na 01, digite o quadro da vista e use o 0 numérico para olhar pela câmera.\nA cena 08 é um passeio para a prévia no Blender. Use a barra de espaço. Não há vídeo exportado.\n')
        tx.write('F10 e F47 | Despensa fechada. F41 | Escada livre. F48 e F49 | Lago e horta. F50 | Ducha aberta. B2H é uma espera tampada.\n')
        tx.write('F51 e F52 | Jardim de chuva e dissipador. Cenas 27 e 28 | Lâmina e percurso. '+sc['Água']+'\n')
        tx.write('Closets e despensa em reboco branco. Espelho de corpo inteiro no closet master à direita da entrada do quarto.\n')
        tx.write('Entrada com dois pilares de pedra e duas lanternas. Sem travessa superior.\n'+sc['Banheiros']+'\n'+sc['Esgoto']+'\n')
        tx.write('O acesso técnico, a estrutura e as instalações requerem projetos executivos. Consulte Abrir.html e Projeto.md.\n\n')
        for k,v in sorted(geo['cenas'].items()):tx.write(k+'     '+v+'\n')
        for k,v in sorted(geo['fotos'].items(),key=lambda x:int(x[0])):tx.write('F%02d    '%int(k)+v+'\n')
assert len(sec.objects)>15
print('ESTUDO',len(sc.objects),len(bpy.data.scenes),len(sc.timeline_markers),flush=True)
if '--previa' not in sys.argv:
    bpy.context.preferences.filepaths.save_version=0
    if W.name!='14':assert not (out/'Casa-Sitio.blend').exists()
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'Casa-Sitio.blend'),compress=True)
def render10(todo,final=False):
    dest=out/'Perspectivas' if final else W/'check'
    pref=bpy.context.preferences.addons['cycles'].preferences
    try:
        pref.compute_device_type='METAL';pref.refresh_devices()
        for d in pref.devices:d.use=d.type=='METAL'
    except TypeError:pass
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

if '--previa' in sys.argv:render10([51,52,127,128,114,118,33,32])
if '--fotos' in sys.argv:render10([51,52,127,128,114,118,107,32,33,1,2,3,4,5,6,7,8,9,21,22,25,26,27,30,31,34,35,37,38,48,49],True)
