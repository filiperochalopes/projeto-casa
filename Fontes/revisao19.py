"""R19 • abrir a R18 original pelo Blender em segundo plano. Usa as funções da base R11."""
import bpy,json,sys,random,time,math
from math import *
from mathutils import Vector,Matrix
from pathlib import Path
root=Path(bpy.data.filepath).resolve().parent
src=root/'R11/Fontes'
W=Path(__file__).resolve().parent;out=W.parent/'Recriacao19'
assert bpy.app.background and len(bpy.data.scenes)==40
for sub in ['Fontes','Perspectivas']:(out/sub).mkdir(parents=True,exist_ok=True)
t0=time.time();random.seed(721);U=random.uniform;pick=random.choice
sc=next(s for s in bpy.data.scenes if s.name.startswith('01 '));bpy.context.window.scene=sc
assert 'R18' in sc.name
B,T,M,R,L,I,FX,LL,HS=list(sc.collection.children)[:9]
base=(src/'Base/casa.py').read_text().splitlines();defs=(src/'revisao.py').read_text().splitlines()
for a,b in [(16,40),(43,64)]:exec('\n'.join(defs[a-1:b]),globals())
def group(n):return next(g for g in bpy.data.collections if g.name.startswith(n+' '))
I=group('06');FX=group('07');L=group('05');tour=scene(8)
P=json.loads((W/'R19.json').read_text())
A=P['agua'];E=A['excesso'];J=E['JC1'];E1=E['E1'];S1=E['S1']
cx,cy=J['centro'];rx,ry=J['raios_fundo'];RX,RY=J['raios_borda'];zb=J['z_fundo'];zt=J['z_borda'];zw=J['z_grelha'];rad=E['diametro_grafico_m']/2
def eixo(p):return Vector((p[0],p[1],p[2]+rad))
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
D=E['contingencia'];Q=D['B3'];pg=D['PG'];rm=D['RM'];s2=D['S2'];X,Y,Z=rm[0];rr=Q['poco_raio'];bot=Q['poco_fundo']

for k in (27,28,29,30):bpy.data.scenes.remove(scene(k))
for g in list(L.children):
    if any(g.name.startswith('L %02d '%k) for k in range(19,29)):
        for ob in list(g.objects):drop(ob)
        bpy.data.collections.remove(g)
for ob in list(I.objects):
    if 'Borda do pomar' in ob.name:drop(ob)
C=child(L,'L 01')
for ob in list(C.objects):
    if ob.name.startswith('Terreno • cota') and abs(ob.location.y+46.175)<.01:drop(ob)
def relva(x,X,y,Y):plane('Terreno • R19',grass,[(x,y,zt),(X,y,zt),(X,Y,zt),(x,Y,zt)])
relva(-22,-9.6,19.4,22.9);relva(-22,5.405,22.9,32.35)
relva(-22,cx-RX,32.35,60);relva(cx+RX,38,32.35,60)
relva(cx-RX,cx+RX,32.35,cy-RY);relva(cx-RX,cx+RX,cy+RY,60)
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

works=col('L 20   •   E1 | traçado pela lateral do pomar',L)
nodes=list(map(eixo,E1))
for i,pos in enumerate(nodes[1:-1],1):
    cp=hatch(['CP1','CP1B','CP1C','CP1D'][i-1],pos.x,pos.y,pos.z-.18,zt+.012,.245,teal)
    for j in (i-1,i+1):
        dr=(nodes[j]-pos).normalized()
        core(cp,pos+dr*.11,pos+dr*.42,.087)
for i,(a,c) in enumerate(zip(nodes,nodes[1:])):
    vec=(c-a).normalized()
    tube('E1 | segmento %d'%(i+1),a+vec*(.23 if i else -.052),c-vec*(.231 if i!=len(nodes)-2 else 0),rad,teal)
    if i==0:tube('E1 | luva',a+vec*.09,a+vec*.174,.084,steel,.02)
side=Vector((-vec.y,vec.x,0)).normalized();up=vec.cross(side).normalized()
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
    t=U(0,2*pi);r=U(0,1)**.5;X=cx+2.78*cos(t)*r;Y=cy+1.45*sin(t)*r
    if hypot(X-u.x,Y-u.y)>.31 and hypot(X+13.05,Y-54.57)>.31:cobble(bat,X,Y,depth(X,Y)+.005,U(.032,.075))
for i in range(154):
    l=U(-.46,1.35);s=U(-.63,.63);X,Y,Z=c+vec*l+side*s
    if l<.1 and abs(s)<.2:continue
    cobble(bat,X,Y,depth(X,Y)+.021,U(.055,.147))
for i in range(34):
    t=U(0,2*pi);x=cx+3.29*cos(t);y=cy+1.98*sin(t)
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

lightAt('JC1 | norte',(-12,54,6),(-11,53,-.4),800,6.7,I,color=(1,.96,.85))
exec('\n'.join(defs[289:299]),globals())
sc.frame_end=60;FX.name='07   /   Câmeras fixas | 1 a 60'
fcam(51,'Depois do pomar | jardim junto à Rua Norte',(-11.6,56.95,8.95),(-11.6,54.18,-.33),19.8,0)
# Corte apenas nesta vista aérea para enxergar a bacia sob a copa
cams[51].data.clip_start=6.53
fcam(52,'JC1 | chegada pelo leito de seixos',(-11.874,53.653,-.162),(-13.36,52.87,-.587),30)
rain=variant('27   •   JC1 | chuva na cota da primeira grelha',list(sc.collection.children));rain.camera=cams[51]
C=col('27   /   JC1 | lâmina eventual',rain.collection)
plane('JC1 | 19 cm de referência',lagoa,ring(rx+.57,ry+.57,zw-.002))
sec=variant('28   •   C1 | E1 pela lateral do pomar',[works,safe]);sec.world=scene(14).world
C=col('28   /   Trajeto aberto da chuva',sec.collection)
for ob in group('L 16').objects:
    if ob.name.startswith('C1 • 20000 L |'):C.objects.link(ob)
for z in [zb,zw,zt]:
    dr=(z-zb)*3;p=ring(rx+dr,ry+dr,z)
    pipe('JC1 | contorno',teal if z==zw else slope,p+p[:1],.047)
strip('JC1 | talude em corte',ring(rx,ry,zb)[:61],ring(RX,RY,zt)[:61],slope)
for ob in garden.objects:
    if 'leito de seixos' in ob.name or 'fundo drenante' in ob.name:C.objects.link(ob)
for p,q in zip(nodes,nodes[1:]):
    dr=(q-p).normalized();k=p.lerp(q,.5);rod('Fluxo E1',teal,k-dr*.37,k+dr*.44,.238,.039,k=24)
sec.camera=camera('E1 | lateral',(-44,35.82,56),(-11.3,35.82,-.44),sec.collection,scale=53.2)
lightAt('E1 | luz',(-15,40,19),(-14,36,-.87),4200,21,sec.collection)
mar=tex=mt['17 | Marinho elétrico']
def label(cam,n,msg,x,y,z,k,m=tex):
    d=bpy.data.curves.new(n,'FONT');d.body=msg;d.size=k;d.align_x='CENTER';d.align_y='CENTER';d.extrude=.0007;d.materials.append(m)
    o=obj(n,d,(x,y,z));o.rotation_euler=cam.rotation_euler
    return o
def arrow(p,q,m,r=.075):
    rod('Sentido do fluxo',m,p,q,r,.002,k=28)

for k,x,y in [('C1',-1.7,13),('CP1',-5.9,18),('B',-20,18),('C',-20,33),('D',-20,48.8),('JC1',-4.3,53.8),('CP2',-7.65,58.2)]:
    label(sec.camera,k,k,x,y,0,.8,mar)
label(sec.camera,'L','E1     /     52,14 m     •     0,47 %',-8,34,0,.82,teal)
D=E['contingencia'];Q=D['B3'];pg=D['PG'];rm=D['RM'];s2=D['S2'];X,Y,Z=rm[0];rr=Q['poco_raio'];bot=Q['poco_fundo']
vio=material('R15 | linha de recalque','6145bc',.31,.16)
fog=material('R15 | porcelana','f3efe2',.35,.07)
signal=material('R15 | chamada','eb992f',.38,.28)
tex=material('R15 | chumbo','162e39',.63)
power=material('R15 | motobomba','007484',.29,.48)
sig=material('R15 | normal','38bc97',.25,.2,glow=.17)
alarm=material('R15 | aviso','b92c17',.24,.15)
clay=mt['R14 | segurança • terracota']
# Caminho passivo. O ponto G permanece dentro do terreno.
grav=col('L 23   •   PG | gravidade e inspeção',L)
g0,g2=map(eixo,pg);vec=(g2-g0).normalized()
core(next(o for o in sc.objects if o.name.startswith('CP2 | parede')),g0+vec*.1,g0+vec*.4,.086)
h=hatch('G',g2.x,g2.y,g2.z-.18,zt+.012,.278,clay)
core(h,g2-vec*.43,g2-vec*.1,.088)
tube('PG | gravidade',g0+vec*.248,g2-vec*.263,rad,clay)
# Proteção no ponto G representada por uma portinhola em sua caixa
for dy in [-.185,-.131]:
    b=g2+vec*dy;tube('G | sede antirretorno',b,b+vec*.046,.075,steel,.026)
rod('G | portinhola de retenção',inox,g2-vec*.084,g2-vec*.072,.092,k=32)
rod('G | dobradiça',steel,g2+Vector((-.1,-.072,.088)),g2+Vector((.1,-.072,.088)),.012)
# Tomada pluvial própria, cinco centímetros acima da primeira
feed=col('L 24   •   S2 | entrada de reserva',L)
d,e=map(eixo,s2);u=(e-d).normalized()
h=hatch('S2',d.x,d.y,d.z-.142,D['S2_grelha'],.225,steel,True)
core(h,d+u*.1,d+u*.41,.087)
tube('S2 | entrada exclusiva de B3',d+u*.214,e-u*(rr-.035),rad,vio)
tube('S2 | identificação',(*s2[0][:2],-.763),(*s2[0][:2],-.747),.225,vio,.045)
# Alarme exterior separado da boia do poço
sx,sy=s2[0][0]-.268,s2[0][1]-.07
cyl('AJ | haste',dark,sx,sy,-.99,.353,.014)
cyl('AJ | nível crítico independente',signal,sx,sy,Q['alarme_jardim']-.036,.072,.037)
cyl('AJ | topo',inox,sx,sy,-.653,.018,.036)
shell=col('L 25   •   PB3 | poço fechado e travado',L)
well=tube('PB3 | parede',(X,Y,bot),(X,Y,zt-.05),rr,con,.085,80)
core(well,e-u*.81,e-u*.39,.087);core(well,(X,Y+.41,Z),(X,Y+.8,Z),.056)
cyl('PB3 | base',con,X,Y,bot-.11,.115,rr+.085,k=80)
tube('PB3 | colar',(X,Y,zt-.068),(X,Y,zt+.016),rr-.037,steel,.126,80)
cyl('PB3 | tampa travada',dark,X,Y,zt-.061,.071,rr-.04,k=80)
for k in [.22,.43,.506]:
    tube('PB3 | nervura',(X,Y,zt+.009),(X,Y,zt+.016),k,steel,.012,64)
for j in range(12):
    a=pi*j/6;cyl('PB3 | trava',inox,X+.45*cos(a),Y+.45*sin(a),zt+.01,.01,.020,k=6)
for k in [-1,1]:cb('PB3 | alça embutida',steel,X,Y+k*.319,zt+.012,.181,.035,.016,.005)
# Conjunto motobomba vertical e pelo menos dois comandos de nível mais alarme separado
gear=col('L 26   •   B3 | conjunto removível e comando de nível',L)
px,py=X,Y-.128
for i in (-1,1):
    cb('B3 | pé',steel,px+i*.112,py,bot+.053,.054,.24,.10,.012)
cyl('B3 | crivo',dark,px,py,bot+.059,.107,.133,k=48)
for i in range(20):
    a=i*pi/10;cyl('B3 | grade',inox,px+.134*cos(a),py+.134*sin(a),bot+.06,.112,.006)
cyl('B3 | voluta',power,px,py,bot+.154,.116,.19,k=48)
cyl('B3 | motor submersível',power,px,py,bot+.275,.188,.141,.125,k=48)
for z,r in [(.146,.179),(.254,.188),(.286,.149),(.457,.129)]:cyl('B3 | flange',steel,px,py,bot+z,.021,r,k=40)
for j in range(18):
    a=pi*j/9
    rod('B3 | aleta',power,(px+.142*cos(a),py+.142*sin(a),bot+.3),(px+.128*cos(a),py+.128*sin(a),bot+.452),.009)
pipe('B3 | alça de içamento',inox,[(X,py+i,bot+z) for i,z in [(-.09,.46),(-.09,.528),(.085,.528),(.085,.46)]],.016)
for i in (-1,1):cyl('B3 | guia inox',inox,X+.23,Y-.1+i*.111,bot+.06,1.824,.013)
cb('B3 | travessa',steel,X+.23,Y-.1,-.236,.044,.31,.028,.008)
for z,k in [(Q['desliga'],'Parada'),(Q['liga'],'Partida'),(Q['alarme'],'Alarme alto')]:
    x=X-.18;y=Y-.31
    rod(k+' | haste',inox,(x,y,z-.062),(x,y,z+.062),.011)
    cyl('B3 | '+k,signal if k!='Alarme alto' else alarm,x,y,z-.036,.072,.051,k=36)
    cyl('B3 | aro',tex,x,y,z-.005,.01,.052,k=36)
pipe('B3 | sonda',steel,[(X-.18,Y-.31,-1.58),(X-.18,Y-.31,-.25),(X-.6,Y-.31,-.25)],.009)
pipe('B3 | cabo ilustrativo',dark,[(X-.09,py,bot+.46),(X-.126,py+.09,-1.34),(X-.12,py+.077,-.49),(X-.15,py,-.31),(X-.65,Y-.24,-.31)],.011)
# Recalque próprio, sem conexão transversal com PG
yr=Y+.19
def vert(n,m,z,Z,r):return cyl(n,m,X,yr,z,Z-z,r,k=36)
pipe('B3 | coluna',vio,[(X,py,-1.892),(X,yr-.04,-1.892),(X,yr,-1.852),(X,yr,Z-.046),(X,yr+.046,Z),(X,Y+.77,Z)],.042)
for z in [-1.792,-1.392,-1.175,-.976,-.763]:
    vert('B3 | flange',steel,z-.011,z+.011,.085)
    for j in range(6):
        a=pi*j/3;cyl('B3 | parafuso',inox,X+.068*cos(a),yr+.068*sin(a),z-.024,.048,.008,k=6)
vert('VR3 | retenção',vio,-1.36,-1.208,.078)
vert('VR3 | colar',brass,-1.3,-1.27,.085)
vert('RG3 | isolamento',vio,-.952,-.792,.066)
rod('RG3 | volante',alarm,(X-.085,yr,-.848),(X-.061,yr,-.848),.079,k=36)
rod('RG3 | eixo',brass,(X-.114,yr,-.848),(X,yr,-.848),.023)
main=col('L 27   •   RM | recalque exclusivo até R',L)
w=Vector(rm[1]);rs=Q['diam_recalque_grafico_m']/2
tube('RM | recalque exclusivo',(X,Y+.753,Z),w-Vector((0,.131,0)),rs,vio,.009)
for y in [58.91]:tube('RM | união',(X,y-.045,Z),(X,y+.045,Z),.041,vio,.015)
hp=hatch('R',w.x,w.y,Z-.21,zt+.012,.24,vio)
core(hp,w-Vector((0,.39,0)),w-Vector((0,.067,0)),.049)
rod('R | espera de recalque',vio,w-Vector((0,.15,0)),w-Vector((0,.106,0)),.05,k=36)

# Painel independente e reserva para alimentação alternativa, fora do poço
board=col('L 28   •   Q3 | painel e previsão de emergência',L)
bx,by=Q['quadro']
cb('Q3 | abrigo',tex,bx,by,.85,.302,.607,.916,.021)
cb('Q3 | alimentação de emergência a dimensionar',sage,bx-.158,by,.60,.032,.556,.365,.012)
cb('Q3 | porta de comando',sage,bx-.158,by,1.043,.032,.556,.477,.012)
cb('Q3 | viseira',tex,bx,by,1.321,.4,.685,.044,.009)
cb('Q3 | fundo de painel',dark,bx-.18,by,1.106,.022,.383,.183,.009)
for k,m in enumerate([sig,signal,alarm]):
    rod('Q3 | estado',m,(bx-.19,by-.107+k*.107,1.113),(bx-.203,by-.107+k*.107,1.113),.021,k=24)
for z in [.69,.904]:cb('Q3 | fecho',steel,bx-.189,by+.216,z,.018,.036,.087,.004)
for i in range(5):cb('Q3 | veneziana',steel,bx-.177,by,.481+i*.024,.016,.286,.008,.002)
cyl('Q3 | sinalizador',dark,bx,by,1.34,.046,.052)
cyl('Q3 | alerta',signal,bx,by,1.381,.07,.044,k=32)

for o in board.objects:
    if o.name.startswith('Q3 |') and o.type=='MESH':o.location.z+=.43
pipe('Q3 | saída até PB3',steel,[(*Q['quadro'],.95)]+[(x,y,-.41) for x,y in Q['rota']],.021)
pipe('Q3 | comando e nível',teal,[(bx-.055,by,.94)]+[(x-.055,y+.11,-.41) for x,y in Q['rota']],.013)
C=board
label0=cb('Q3 | identificação',fog,bx-.183,by,1.339,.009,.218,.068,.002)
ft=bpy.data.curves.new('Q3','FONT');ft.body='Q3    /    B3';ft.size=.034;ft.align_x='CENTER';ft.align_y='CENTER';ft.materials.append(tex)
obj('Q3 | painel na parede',ft,(bx-.19,by,1.34)).rotation_euler=(pi/2,0,-pi/2)
fcam(53,'Comando Q3 | fachada leste',(-2.47,10.12,1.49),(-.28,10.72,1.302),31)
# Cena de corte. Metade da parede removida só para leitura, com os equipamentos reais.
detail=variant('29   •   B3 | corte da estação de emergência',[gear])
detail.world=scene(14).world
C=col('29   /   PB3 | seção explicativa',detail.collection)
def arc(r,z):return [(X+r*cos(j*pi/64),Y+r*sin(j*pi/64),z) for j in range(-32,33)]
vs=arc(rr,bot)+arc(rr+.085,bot)+arc(rr+.085,zt-.05)+arc(rr,zt-.05)
fs=[]
for i in range(4):
    for j in range(64):fs.append((65*i+j,65*i+j+1,65*((i+1)%4)+j+1,65*((i+1)%4)+j))
fs+=[(0,65,130,195),(64,259,194,129)]
part=mesh('PB3 | meia parede',vs,fs,con)
core(part,e-u*.81,e-u*.38,.087);core(part,(X,Y+.41,Z),(X,Y+.8,Z),.056)
for o in shell.objects:
    if any(key in o.name for key in ('base','tampa','trava','alça','nervura','colar')):C.objects.link(o)
tube('S2 | trecho de chegada',(X,Y-1.34,-.966),(X,Y-rr+.036,-.982),rad,vio)
tube('RM | vista de corte',(X,Y+.753,Z),(X,Y+1.39,Z),rs,vio)
for k in [-1,1]:
    cb('PB3 | terreno',con,X,Y+k*.99,zt-.035,.82,.61,.07,.008)
    cb('PB3 | grama',grass,X,Y+k*.99,zt+.006,.82,.61,.019,.005)
fc=detail.camera=camera('B3 | poço de emergência', (X-7,Y-.13,.389),(X,Y,-1.062),detail.collection,scale=4.45)
lightAt('B3 | dia',(X-3,Y-2,3),(X,Y,-1),250,3,detail.collection,color=(1,.96,.87))
lightAt('B3 | rebote',(X-1.5,Y+2,-.35),(X,Y,-1.35),80,3,detail.collection,color=(.64,.79,1))
def note29(msg,h,off,pt=None,m=tex):
    label(fc,'Corte | '+msg,msg,X-.39,Y+off,h,.075,m)
    if pt:
        v=1 if off>0 else -1
        pipe('Guia',m,[(X-.39,Y+off-v*.48,h),(X-.39,Y+v*.73,h),pt],.004)
note29('S2   /   ENTRADA',-.758,-1.145,None,vio)
note29('RM   /   RECALQUE',-.454,1.16,None,vio)
note29('Alarme    −0,91',-1.096,-1.38,(X-.19,Y-.342,-.91),alarm)
note29('Partida    −1,13',-1.326,-1.38,(X-.19,Y-.342,-1.13))
note29('Parada    −1,47',-1.605,-1.38,(X-.19,Y-.342,-1.47))
note29('Registro',-.98,1.38,(X-.1,yr+.041,-.85))
note29('Retenção',-1.30,1.38,(X-.066,yr+.08,-1.295))
note29('B3   /   SUBMERSÍVEL',-1.855,1.38,(X-.16,py+.111,-1.78),power)
arrow((X,Y+.855,Z),(X,Y+1.045,Z),vio,.081)
arrow((X,Y-1.145,-.966),(X,Y-.94,-.973),vio,.115)
# Caminhos até a testada e cotas. Sem projetar rede municipal fictícia.

plan=variant('30   •   Rua Norte | poço e esperas G e R',[grav,feed,gear,shell,main,safe])
plan.world=scene(14).world
C=col('30   /   Ampliação da frente norte',plan.collection)
for z in [zt,zw]:
    dx=3*(z-zb)
    pipe('JC1 | perímetro',sage,[(cx+(rx+dx)*cos(pi*i/48),cy+(ry+dx)*sin(pi*i/48),z) for i in range(97)],.031)
pc=plan.camera=camera('G e R | trecho final',(-12.1,37,32),(-12.1,56.4,-.66),plan.collection,scale=15.6)
lightAt('G e R | dia',(-13,51,9),(-13,56,-.85),950,8,plan.collection)
for k,x,y,z,m in [('S1',-10.85,54.85,-.52,clay),('S2',-14.05,54.54,-.62,vio),('CP2',-10.47,58.12,-.23,clay),('PB3',-15.12,57.97,-.39,vio),('G',-10.85,59.38,-.12,clay),('R',-14.23,59.36,-.19,vio),('JC1',-11.6,53.12,-.29,tex),('RUA NORTE     /     SEM LIGAÇÃO',-12,60.62,-.12,tex)]:
    label(pc,k,k,x,y,z,.26,m)
pipe('Testada norte',tex,[(-19,60,-.15),(-5,60,-.15)],.033)
for g in (feed,shell,gear):sec.collection.children.link(g)
# Acesso restrito ao jardim. O piquete e a água de beber permanecem separados da chuva.
area=P['pomar19']
C=col('L 30   •   Proteção e BC1 | água limpa',L)
x,X,y,Y=area['cerca']
def cerca(a,b,c,d,portao=False):
    n=ceil(hypot(c-a,d-b)/1.91)
    for j in range(n+1):cb('JC1 | montante',steel,a+(c-a)*j/n,b+(d-b)*j/n,.51,.055,.055,1.34,.004)
    for z in (-.084,1.135):bar('JC1 | travessa',steel,(a,b,z),(c,d,z),.041,.041)
    bat=Batch()
    for j in range(1,12):rodgeo(bat,(a,b,j*.10-.08),(c,d,j*.10-.08),.0031,.0031,5)
    n=ceil(hypot(c-a,d-b)/.064)
    for j in range(n):
        p=a+(c-a)*j/n;q=b+(d-b)*j/n;rodgeo(bat,(p,q,-.084),(p,q,1.136),.0031,.0031,5)
    bat.end('JC1 | tela de proteção',steel)
    if portao:
        bar('JC1 | folha de serviço',deck,(a,b,.03),(a,d,1.113),.041,.066)
        cb('JC1 | fecho elevado',steel,a+.035,b+.07,1.086,.083,.138,.102,.009)
cerca(x,y,X,y);cerca(x,y,x,Y);cerca(X,y,X,56.8);cerca(X,56.8,X,58.25,True);cerca(X,58.25,X,Y)
# O muro da Rua Norte fecha o quarto lado
bx,by=area['bebedouro']
cb('BC1 | base drenada',stone,bx,by,-.106,2.18,1.48,.11,.025)
for t in (-1,1):cb('BC1 | apoio',con,bx+t*.427,by,.036,.147,.47,.177,.01)
cb('BC1 | fundo',inox,bx,by,.132,1.26,.53,.056,.021)
for t in (-1,1):
    cb('BC1 | borda',inox,bx,by+t*.249,.227,1.26,.039,.196,.014)
    cb('BC1 | alça',inox,bx+t*.612,by,.227,.039,.491,.196,.014)
cb('BC1 | água limpa',lagoa,bx,by,.263,1.186,.457,.019,.008)
lightAt('BC1 | luz de apoio',(-3.4,51.35,3.1),(-4.2,52.4,0),255,3.4,I,color=(1,.96,.86))
fcam(59,'BC1 | bebedouro separado da chuva',(-2.73,50.79,.96),(-4.88,53.12,.22),23,.009)
C=col('L 31   •   B2P | proposta de gotejo setorizado',L)
pipe('B2P | reserva de traçado',teal,[(a,b,-.542) for a,b in area['irrigacao']],.019)
for a in (-3,-9,-15):
    pipe('B2P | linha do pomar',teal,[(a,45.3,-.542),(a,48.7,-.31)],.012)
    pipe('B2P | linha do pomar',teal,[(a,45.3,-.542),(a,41.45,-.31)],.012)
# Estação lateral e visor integral.
C=child(B,'S 04')
for o in list(C.objects):
    if o.name.startswith(('Tampo','Pés | mesa','Assento','Espaldar','Cadeira • pés')) and -o.location.y<1.55 and o.location.x<3:drop(o)
carpet=material('19 | Carpete modular • aveia','938778',.96,0,('bab1a3',27,.0015,345,(1,2.7,1)))
coarse=material('19 | Carpete modular • urdume','918574',.96,0,('bfb6a8',24,.0015,340,(2.7,1,1)))
z=-2.94
for j in range(9):
    for k in range(11):box('Carpete removível',carpet if (j+k)%2 else coarse,.5*j+.00048,.5*(j+1)-.00048,.5*k+.00048,min(5.448,.5*(k+1)-.00048),-2.949,z,.00051)
runpiece(562,577)
tab(4.05,2.22,z,.82,2.2,.756,oak)
cb('Mesa | calha',steel,4.352,2.22,z+.635,.139,1.83,.099,.009)
for t in [-1,1]:
    cb('Mesa | passa-fio',dark,4.293,2.22+t*.84,z+.755,.069,.137,.01,.004)
# Telas de 27 pol. sobre braços. Painéis com barras gráficas abstratas
face=material('19 | Tela azul petróleo','162f3b',.41,.1,glow=.26)
acc=material('19 | Interface','65acaa',.54,glow=.44)
for m in [-1,0,1]:
    ax=4.184-abs(m)*.107;ay=2.22+m*.617;az=z+1.138;angle=m*.307
    def screen(n,ma,x,y,h,dx,dy,dz,b=.002):
        o=cb(n,ma,ax+x*cos(angle)-y*sin(angle),ay+y*cos(angle)+x*sin(angle),az+h,dx,dy,dz,b)
        o.rotation_euler.z=-angle
    screen('Monitor | moldura',dark,0,0,0,.044,.611,.359,.009)
    screen('Monitor | tela',face,-.022,0,.003,.003,.594,.337)
    for i in range(7):
        screen('Monitor | interface',acc,-.024,0,.135,.0019,.54,.009)
        screen('Monitor | dados',acc if i%3 else sage,-.024,.137,.081-i*.031,.0019,U(.12,.216),.006)
        screen('Monitor | gráfico',sage if i%3 else acc,-.024,-.043-i*.033,-.099+(.017*i),.0019,.019,.047+i*.029)
    cyl('Monitor | braço',dark,4.337,ay,z+.75,.433,.021)
    bar('Monitor | articulação',steel,(ax,ay,az),(4.337,ay,az),.054,.04)
cb('Mesa | base de feltro',enam if 'enam' in globals() else tex,3.825,2.224,z+.76,.292,.827,.007,.003)
cb('Mesa | teclado',dark,3.852,2.219,z+.772,.162,.454,.019,.007)
for i in range(5):
    for k in range(15):cb('Tecla',slate,3.793+.03*i,2.023+.028*k,z+.786,.024,.024,.009,.002)
cb('Mouse',slate,3.83,1.906,z+.784,.106,.064,.044,.021)
for i in range(5):
    a=i*pi*2/5
    x=3.224+.29*cos(a);y=2.222+.29*sin(a)
    bar('Cadeira | base',steel,(3.224,2.222,z+.14),(x,y,z+.074),.044,.036)
    cyl('Cadeira | rodízio',dark,x,y,z,.069,.027)
cyl('Cadeira | pistão',inox,3.224,2.222,z+.093,.345,.045)
cb('Cadeira | assento',sage,3.224,2.222,z+.451,.53,.524,.107,.052)
cb('Cadeira | encosto',sage,2.96,2.222,z+.771,.093,.492,.667,.044)
for k in [-1,1]:
    cb('Apoio de braço',dark,3.222,2.222+.267*k,z+.67,.317,.062,.044,.021)
    cb('Apoio',steel,3.205,2.222+.267*k,z+.541,.043,.034,.257)
lightAt('Escritório | luz quente',(2.605,3.516,-.436),(3.46,2.15,-2.22),90,2.08,I,color=(1,.919,.793))
fcam(20,'Escritório | mesa lateral e visor livre',(1.225,4.867,-1.374),(2.847,1.272,-1.916),17.4,.013)
fcam(58,'Escritório | três monitores e carpete',(.739,1.204,-1.54),(3.927,2.307,-1.91),23,.017)
fcam(60,'Suíte 1 | dormitório e acesso ao banho',(4.206,4.746,1.481),(1.35,2.94,1.039),17.5,.023)
def nome(t):
    if t.endswith('Closet da suíte'):t+=' master'
    if t.startswith('Suíte |') or '•   Suíte |' in t or '  Suíte |' in t:t=t.replace('Suíte |','Suíte master |')
    for a,b in [('Suíte 3','Suíte 2'),('suíte 3','suíte 2'),('Suíte 03','Suíte 2'),('do quarto 1','da suíte 1'),('do quarto 3','da suíte 2'),('Quarto 1','Suíte 1'),('Quarto 2','Quarto'),('Quarto 3','Suíte 2'),('quartos 1 e 2','suíte 1 e quarto'),('quarto 3','suíte 2'),('Closet 2','Closet do quarto'),('closet 2','closet do quarto'),('SUÍTE 3','SUÍTE 2'),('QUARTO 1','SUÍTE 1'),('QUARTO 2','QUARTO'),('QUARTO 3','SUÍTE 2')]:
        t=t.replace(a,b)
    return t
import re
def etiqueta(t):
    t=nome(t)
    if 'Comando Q3' in t or t.startswith(('Q3 |','Q3 e B3','L 28','C21 |')):return t
    return re.sub(r'\bQ[123]\b',lambda m:{'Q1':'Suíte 1','Q2':'Quarto','Q3':'Suíte 2'}[m.group()],t)
for s in bpy.data.scenes:s.name=nome(s.name)
for o in list(bpy.data.objects)+list(bpy.data.collections):
    before=o.name;after=etiqueta(before)
    if before.startswith('Q3 | porta do banho'):after=before.replace('Q3','Suíte 2')
    if after!=before:o.name=after
for mk in sc.timeline_markers:mk.name=nome(mk.name)
for ob in scene(34).objects:
    if ob.name.startswith('Proteção DPS'):ob.data.materials[0]=material('19 | DPS azul','689cbd',.55)
    elif ob.type=='FONT' and ob.data.body.startswith('FUNÇÕES'):ob.data.body='LARANJA   /   RESERVA'
    elif ob.type=='FONT' and ob.data.body=='REDE   +   BATERIA':ob.data.body='AZUL   /   DPS'
sc.name='01   •   R19 PRINCIPAL | Casa e pomar | 60 vistas'
sc['Estudo']='Casa de sítio • Bahia • R19'
sc['Banheiros']='Suíte 1 e suíte 2 no térreo. Social 1 e quarto sem banho privativo. Suíte master no piso superior.'
sc['Água']='JC1 na frente norte, B3 e esperas G/R dentro do lote. Q3 na parede leste, BC1 independente. B4 exclusiva na torre.'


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

shots[19]=('Escritório | três telas e visor livre',(1.32,4.885,-1.396),(1.098,3.403,-1.446),(2.741,.88,-1.559),17.2,(3.726,1.888,-1.704),.027)
take('Jardim de chuva | Rua Norte',(-11.6,55.71,5.17),(-11.81,55.35,3.15),(-11.6,54.18,-.33),19.8,(-12.12,53.17,-.25),0)
exec('\n'.join(defs[400:423]).replace('28,26,22','28,37,26,22').replace('24,10,8','24,10,34,8').replace('20,21,27','20,21,35,36,27').replace('12,13,14,15,16,25','12,29,13,30,31,32,14,15,33,16,25'),globals())

geo=json.loads((root/'Fontes/geometria.json').read_text())
geo['passeio']=[[a,b,nome(t)] for a,b,t in toc]
for mk in tour.timeline_markers:mk.name=nome(mk.name)
geo.update(cenas={s.name[:2]:s.name.split('•')[-1].strip() for s in bpy.data.scenes},fotos={str(t.frame):t.camera.name.split('•')[-1].strip() for t in sc.timeline_markers})
assert 'Comando Q3' in geo['fotos']['53'] and 'Suíte 2' in geo['fotos']['45']
assert 'master' in geo['fotos']['17']
assert len(geo['passeio'])==34 and len(geo['fotos'])==60
(out/'Fontes/geometria.json').write_text(json.dumps(geo,ensure_ascii=False,indent=2))
for s in bpy.data.scenes:s.use_fake_user=True
bpy.context.window.scene=sc;sc.frame_set(20);sc.camera=cams[20]
for screen in bpy.data.screens:
    for ar in screen.areas:
        if ar.type=='VIEW_3D':
            sp=ar.spaces.active;sp.use_local_camera=False;sp.camera=sc.camera;sp.clip_end=700
            sp.overlay.show_overlays=False;sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
            sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=6
bpy.context.view_layer.update()
for tx in bpy.data.texts:
    if 'LEIA-ME' in tx.name:
        tx.clear();tx.name='LEIA-ME • R19'
        tx.write('CASA DE SÍTIO     /     R19     •     Estudo preliminar em metros\n\n')
        tx.write('Use o seletor de cenas. Na 01, digite o quadro da vista e use o 0 numérico para olhar pela câmera.\nA cena 08 é um passeio para a prévia no Blender. Use a barra de espaço. Não há vídeo exportado.\n')
        tx.write('F10 e F47 | Despensa fechada. F41 | Escada livre. F48 e F49 | Lago e horta. F50 | Ducha aberta. B2H é uma espera tampada.\n')
        tx.write('F60 | Suíte 1. F20 e F58 | Escritório com três telas. F59 | Bebedouro. F53 | Q3 na fachada. 29 | Corte de B3. 30 | Linhas até a frente norte.\nF51 e F52 | Jardim de chuva e dissipador. Cenas 27 e 28 | Lâmina e percurso. '+sc['Água']+'\n')
        tx.write('Cobertura | S16, S31, S32, F54 e F55. '+sc['Cobertura']+'\n')
        tx.write('S34 | Laranja = reserva, marfim = circuito. DPS em azul. F56 e F57 | Patamar e casa técnica. Cenas 33 a 35 | serviço, setores e rotas. '+sc['Elétrica']+'\n')
        tx.write('Closets e despensa em reboco branco. Espelho de corpo inteiro no closet master à direita da entrada do quarto.\n')
        tx.write('Entrada com dois pilares de pedra e duas lanternas. Sem travessa superior.\n'+sc['Banheiros']+'\n'+sc['Esgoto']+'\n')
        tx.write('O acesso técnico, a estrutura e as instalações requerem projetos executivos. Consulte Abrir.html e Projeto.md.\n\n')
        for k,v in sorted(geo['cenas'].items()):tx.write(k+'     '+v+'\n')
        for k,v in sorted(geo['fotos'].items(),key=lambda x:int(x[0])):tx.write('F%02d    '%int(k)+v+'\n')
assert len(bpy.data.scenes)==40
print('ESTUDO',len(sc.objects),len(bpy.data.scenes),len(sc.timeline_markers),flush=True)
if '--previa' not in sys.argv:
    bpy.context.preferences.filepaths.save_version=0
    assert not (out/'Casa-Sitio.blend').exists()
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
        s.cycles.device='CPU' if '--ci' in sys.argv else 'GPU';s.cycles.samples=(6 if '--ci' in sys.argv else 17) if final else 5
        s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2
        s.render.use_persistent_data=s==sc
        s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96 if final else 90
        s.render.resolution_percentage=100 if final else 30
        key='F%02d'%n if n<100 else 'S%02d'%(n-100)
        s.render.filepath=str(dest/(key+'.jpg'))
        print('FOTO',key,s.camera.name,flush=True)
        bpy.ops.render.render(scene=s.name,write_still=True)
    print('Pronto',flush=True)


if '--ci' in sys.argv or '--fotos' in sys.argv:render10([51,127] if '--jardim' in sys.argv else [60,20,58,53,51,52,59,32,33,22,134,102,107,127,128,129,130],True)
