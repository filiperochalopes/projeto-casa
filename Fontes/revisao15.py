"""R15 • abrir a R14 original pelo Blender em segundo plano. Usa as funções da base R11."""
import bpy,json,sys,random,time,math
from math import *
from mathutils import Vector,Matrix
from pathlib import Path
root=Path(bpy.data.filepath).resolve().parent
src=root/'R11/Fontes'
W=Path(__file__).resolve().parent;out=W.parent/'Recriacao15'
assert bpy.app.background and len(bpy.data.scenes)==28
for sub in ['Fontes','Perspectivas']:(out/sub).mkdir(parents=True,exist_ok=True)
t0=time.time();random.seed(721);U=random.uniform;pick=random.choice
sc=next(s for s in bpy.data.scenes if s.name.startswith('01 '));bpy.context.window.scene=sc
assert 'R14' in sc.name
B,T,M,R,L,I,FX,LL,HS=list(sc.collection.children)[:9]
base=(src/'Base/casa.py').read_text().splitlines();defs=(src/'revisao.py').read_text().splitlines()
for a,b in [(16,40),(43,64)]:exec('\n'.join(defs[a-1:b]),globals())
def group(n):return next(g for g in bpy.data.collections if g.name.startswith(n+' '))
I=group('06');FX=group('07');L=group('05');tour=scene(8)
P=json.loads((W/'R15.json').read_text())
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
sec=scene(28);rain=scene(27)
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
g0,g1,g2=map(eixo,pg);vec=Vector((0,1,-.01)).normalized()
core(next(o for o in sc.objects if o.name=='CP2 | parede'),g0+vec*.1,g0+vec*.4,.086)
for o in sc.objects:
    if o.name.startswith('S1 | coletor secundário'):o['Destino']=E['CP2']
for n,c in [('CP3',g1),('G',g2)]:
    h=hatch(n,c.x,c.y,c.z-.18,zt+.012,.278,clay)
    core(h,c-vec*.43,c+vec*(.43 if n=='CP3' else -.1),.088)
for p,q in [(g0,g1),(g1,g2)]:
    a=tube('PG | condução por gravidade',p+vec*.253,q-vec*.263,rad,clay)
    a['Nota']='Hipótese de queda de 1%. Sem autorização para ligação à rua.'
    for t in [.2,.45,.7,.95]:
        b=p.lerp(q,t);tube('PG | união',b-vec*.07,b+vec*.07,.084,clay,.013)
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
tube('S2 | identificação',(*s2[0][:2],-.623),(*s2[0][:2],-.607),.225,vio,.045)
# Alarme exterior separado da boia do poço
sx,sy=s2[0][0]-.268,s2[0][1]-.07
cyl('AJ | haste',dark,sx,sy,-.81,.353,.014)
cyl('AJ | nível crítico independente',signal,sx,sy,Q['alarme_jardim']-.036,.072,.037)
cyl('AJ | topo',inox,sx,sy,-.49,.018,.036)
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
for y in [33,39,45,51,57]:tube('RM | união',(X,y-.045,Z),(X,y+.045,Z),.041,vio,.015)
hp=hatch('R',w.x,w.y,Z-.21,zt+.012,.24,vio)
core(hp,w-Vector((0,.39,0)),w-Vector((0,.067,0)),.049)
rod('R | espera de recalque',vio,w-Vector((0,.15,0)),w-Vector((0,.106,0)),.05,k=36)

# Painel independente e reserva para alimentação alternativa, fora do poço
board=col('L 28   •   Q3 | painel e previsão de emergência',L)
bx,by=Q['quadro']
cb('Q3 | base',con,bx,by,-.12,.41,.77,.136,.016)
for k in [-1,1]:cb('Q3 | coluna',steel,bx,by+k*.207,.39,.072,.066,.88,.009)
cb('Q3 | abrigo',tex,bx,by,.85,.302,.607,.916,.021)
cb('Q3 | alimentação de emergência a dimensionar',sage,bx+.158,by,.60,.032,.556,.365,.012)
cb('Q3 | porta de comando',sage,bx+.158,by,1.043,.032,.556,.477,.012)
cb('Q3 | viseira',tex,bx,by,1.321,.4,.685,.044,.009)
cb('Q3 | fundo de painel',dark,bx+.18,by,1.106,.022,.383,.183,.009)
for k,m in enumerate([sig,signal,alarm]):
    rod('Q3 | estado',m,(bx+.19,by-.107+k*.107,1.113),(bx+.203,by-.107+k*.107,1.113),.021,k=24)
for z in [.69,.904]:cb('Q3 | fecho',steel,bx+.189,by+.216,z,.018,.036,.087,.004)
for i in range(5):cb('Q3 | veneziana',steel,bx+.177,by,.481+i*.024,.016,.286,.008,.002)
cyl('Q3 | sinalizador',dark,bx,by,1.34,.046,.052)
cyl('Q3 | alerta',signal,bx,by,1.381,.07,.044,k=32)
pipe('Q3 | eletroduto conceitual',steel,[(bx,by,.41),(bx,by,-.31),(X-.53,by,-.31)],.026)
exec('\n'.join(defs[289:299]),globals())
sc.frame_end=53
fcam(53,'Jardim | painel e acesso à bomba',(-15.87,31.083,1.443),(-18.378,29.405,.392),26,.008)
def label(cam,n,msg,x,y,z,k,m=tex):
    d=bpy.data.curves.new(n,'FONT');d.body=msg;d.size=k;d.align_x='CENTER';d.align_y='CENTER';d.extrude=.0007;d.materials.append(m)
    o=obj(n,d,(x,y,z));o.rotation_euler=cam.rotation_euler
    return o
def arrow(p,q,m,r=.075):
    rod('Sentido do fluxo',m,p,q,r,.002,k=28)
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
plan=variant('30   •   Rua Norte | duas esperas no lote',[grav,feed,gear,shell,board,main,group('L 21')])
plan.world=scene(14).world
C=col('30   /   Contingência | leitura de trajeto',plan.collection)
for z in [zt,zw]:
    dx=(z-zb)/.3
    pipe('JC1 | perímetro',sage,[(cx+(rx+dx)*cos(pi*i/48),cy+(ry+dx)*sin(pi*i/48),z) for i in range(97)],.042)
# Vista a partir do poente. O norte fica à direita.
pc=plan.camera=camera('G e R | percurso desde o jardim',(-47,40.17,49),(-16.84,40.17,-.66),plan.collection,scale=45.5)
lightAt('Rede | dia',(-26,37,19),(-17,38,-.9),3550,22,plan.collection)
for x,z,m in [(-16.7,-1.085,clay),(X,Z,vio)]:
    for y in [33,39,46,52,57]:
        h=z-(y-Y)*.01 if m==clay else z
        arrow((x,y-.41,h),(x,y+.41,h),m,.243)
for n,t,x,y,z,k,m in [('G','G    /    GRAVIDADE',-13.93,43.78,-1.18,.69,clay),('R','R    /    BOMBA',-20.33,43.78,-.61,.69,vio),('J','JC1',cx,24.25,.53,.65,tex),('S','S1  /  CP2',-13.68,29.9,-.21,.62,clay),('B','S2  /  B3',-21.72,29.9,-.58,.62,vio),('GP','G',-15.57,59.37,-.04,.63,clay),('RP','R',-19.38,59.37,-.04,.63,vio),('N','RUA NORTE     /     LIGAÇÃO A CONFIRMAR',-16.84,40.65,-12.2,.655,tex)]:
    label(pc,n,t,x,y,z,k,m)
pipe('Testada norte',tex,[(-23.6,60,-.15),(-10.5,60,-.15)],.048)
# A cena 28 termina em CP2. A continuação pode ser vista na cena 30.
for o in sec.objects:
    if o.type=='FONT' and 'CP2' in o.data.body:o.data.body='CP2   /   30'
for colx in [feed,shell,gear]:sec.collection.children.link(colx)
sc.name='01   •   R15 PRINCIPAL | Social + Suíte 3 | 53 vistas'
sc['Estudo']='Casa de sítio • Bahia • R15'
sc['Água']='C1 → E1 → JC1. S1 por gravidade e S2 com B3 independente. Cenas 29 e 30. Folhas 21 e 22. Duas esperas sem ligação pública.'
detail['Nota']='Níveis de desenho. Verificar autonomia, altura manométrica, partidas, refrigeração, alarme e proteção antes da execução.'
plan['Destino']=D['destino']


geo=json.loads((root/'Fontes/geometria.json').read_text())
geo.update(cenas={s.name[:2]:s.name.split('•')[-1].strip() for s in bpy.data.scenes},fotos={str(t.frame):t.camera.name.split('•')[-1].strip() for t in sc.timeline_markers})
assert len(geo['passeio'])==34 and len(geo['fotos'])==53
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
        tx.clear();tx.name='LEIA-ME • R15'
        tx.write('CASA DE SÍTIO     /     R15     •     Estudo preliminar em metros\n\n')
        tx.write('Use o seletor de cenas. Na 01, digite o quadro da vista e use o 0 numérico para olhar pela câmera.\nA cena 08 é um passeio para a prévia no Blender. Use a barra de espaço. Não há vídeo exportado.\n')
        tx.write('F10 e F47 | Despensa fechada. F41 | Escada livre. F48 e F49 | Lago e horta. F50 | Ducha aberta. B2H é uma espera tampada.\n')
        tx.write('F53 | Painel. 29 | Corte de B3. 30 | Linhas até a frente norte.\nF51 e F52 | Jardim de chuva e dissipador. Cenas 27 e 28 | Lâmina e percurso. '+sc['Água']+'\n')
        tx.write('Closets e despensa em reboco branco. Espelho de corpo inteiro no closet master à direita da entrada do quarto.\n')
        tx.write('Entrada com dois pilares de pedra e duas lanternas. Sem travessa superior.\n'+sc['Banheiros']+'\n'+sc['Esgoto']+'\n')
        tx.write('O acesso técnico, a estrutura e as instalações requerem projetos executivos. Consulte Abrir.html e Projeto.md.\n\n')
        for k,v in sorted(geo['cenas'].items()):tx.write(k+'     '+v+'\n')
        for k,v in sorted(geo['fotos'].items(),key=lambda x:int(x[0])):tx.write('F%02d    '%int(k)+v+'\n')
assert len(sec.objects)>15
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
        s.cycles.device='CPU' if '--ci' in sys.argv else 'GPU';s.cycles.samples=(10 if '--ci' in sys.argv else 17) if final else 5
        s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2
        s.render.use_persistent_data=s==sc
        s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96 if final else 90
        s.render.resolution_percentage=100 if final else 30
        key='F%02d'%n if n<100 else 'S%02d'%(n-100)
        s.render.filepath=str(dest/(key+'.jpg'))
        print('FOTO',key,s.camera.name,flush=True)
        bpy.ops.render.render(scene=s.name,write_still=True)
    print('Pronto',flush=True)


if '--previa' in sys.argv:render10([129,130,53,51,128])
if '--ci' in sys.argv:render10([129,130,53,51,127,128,107,32,33],True)
if '--fotos' in sys.argv:render10([129,130,53,51,127,128,107,32,33,30,31,34,35,37,38,2,4,21,25,27,48,49],True)
