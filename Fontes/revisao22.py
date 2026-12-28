"""R22 • abrir a R21 original pelo Blender em segundo plano. Usa as funções da base R11."""
import bpy,json,sys,random,time,math
from math import *
from mathutils import Vector,Matrix
from pathlib import Path
root=Path(bpy.data.filepath).resolve().parent
src=root/'R11/Fontes'
W=Path(__file__).resolve().parent;out=W.parent/'Recriacao22'
assert bpy.app.background and len(bpy.data.scenes)==40
for sub in ['Fontes','Perspectivas']:(out/sub).mkdir(parents=True,exist_ok=True)
t0=time.time();random.seed(721);U=random.uniform;pick=random.choice
sc=next(s for s in bpy.data.scenes if s.name.startswith('01 '));bpy.context.window.scene=sc
assert 'R21' in sc.name
B,T,M,R,L,I,FX,LL,HS=list(sc.collection.children)[:9]
base=(src/'Base/casa.py').read_text().splitlines();defs=(src/'revisao.py').read_text().splitlines()
for a,b in [(16,40),(43,64)]:exec('\n'.join(defs[a-1:b]),globals())
def group(n):return next(g for g in bpy.data.collections if g.name.startswith(n+' '))
I=group('06');FX=group('07');L=group('05');tour=scene(8)
P=json.loads((W/'R22.json').read_text())
A=P['agua'];E=A['excesso'];J=E['JC1'];E1=E['E1'];S1=E['S1']
# Revisão com as mesmas referências de cena, sem abrir uma janela ou renderizar animação.
exec('\n'.join(defs[289:299]),globals())
M=group('03'); B=group('01')

zB=-2.95;z=zB
runpiece(562,604)
Q=P['moradia']; T=group('02');R=group('04')
def xy(o):return o.location.x,-o.location.y
def link(c,o):
    if o.name not in c.objects:c.objects.link(o)
def select(c,src,pred):
    for o in src.all_objects:
        if pred(o):link(c,o)
def col22(n):return bpy.data.collections.new(n)
ivory=material('22 | Linho natural','eee7d7',.87)
sand=material('22 | Avelã','c59765',.68)
sage22=material('22 | Sálvia','58726a',.52)
copper=material('22 | Terra','b06339',.57)
mat=material('22 | Grafite','263637',.46,.15)
paper=material('22 | Fundo maquete','f8f3e8',.96)
def shift(objs,x,y,ang):
    for o in objs:o.matrix_world=Matrix.Translation(V((x,y,0)))@Matrix.Rotation(ang,4,'Z')@o.matrix_world
# Banho permanente e porta do depósito
for o in list(group('S 02').objects):
    if o.name.startswith('Depósito • oficina'):drop(o)
for o in list(group('S 04').objects):
    x,y=xy(o)
    if x>7.08 and 5.35<y<6.01:drop(o)
# As peças em alvenaria da R10 estão em uma coleção distinta do mobiliário de madeira.
rack=group('S 05')
for o in list(rack.objects):
    if xy(o)[0]>8.47 and xy(o)[1]>5.351:drop(o)
assert not any(xy(o)[0]>7.12 and 5.35<xy(o)[1]<6.05 for o in rack.objects)
C=col('S 22  •  Banho de apoio permanente',B)
(a,b),(c,d)=Q['portas']
wall('Depósito e banho','X',5.275,7.10,11.70,z,-.22,[(a,b,z,z+2.15),(c,d,z,z+2.15)],con)
door('Depósito • acesso','X',5.275,c,d,z,2.15,wood)
box('Banho • porta de correr',oak,a-.05,b+.05,5.372,5.417,z+.015,z+2.192,.009)
cb('Banho • pega',frame,a+.05,5.427,z+1,.024,.032,.31,.007)
box('Guia de correr',steel,a-.063,b+1.09,5.35,5.432,z+2.19,z+2.26,.007)
box('Parede do banho',con,7.10,9,2.65,2.8,z,-.22)
box('Divisória hidráulica',con,8.85,9,2.8,5.2,z,-.22)
room('Banho do subsolo',*Q['banho'],z,-.22,dict(n=[(a,b,z,z+2.15)]))
box('Piso antiderrapante',wet,*Q['box'],z+.004,z+.012,.002)
shower(8.712,3.223,z,-1)
box('Vidro fixo',clear,7.969,8.834,3.731,3.744,z+.014,z+2.093,.003)
box('Perfil de piso',inox,7.969,8.834,3.729,3.747,z+.013,z+.041)
cb('Ralo linear',frame,8.32,3.02,z+.015,.72,.037,.009)
start=set(C.objects);toilet(0,0,z);bpy.context.view_layer.update()
shift(set(C.objects)-start,8.823,4.158,-pi/2)
cb('Lavatório | madeira',oak,8.604,4.87,z+.52,.415,.573,.51,.01)
cb('Lavatório | pedra',micro,8.59,4.87,z+.798,.46,.6,.071,.008)
orb('Cuba',cer,8.576,4.87,z+.856,.17,.201,.096)
orb('Cuba fundo',micro,8.576,4.87,z+.909,.129,.164,.052)
pipe('Misturador',inox,[(8.77,4.867,z+.82),(8.77,4.867,z+1.137),(8.55,4.867,z+1.137),(8.55,4.867,z+1.084)],.018)
rod('Espelho • bronze',brass,(8.799,4.858,z+1.57),(8.83,4.858,z+1.57),.302,k=64)
rod('Espelho',mirror,(8.794,4.858,z+1.57),(8.799,4.858,z+1.57),.29,k=64)
box('EX-S • grelha',ivory,8.808,8.842,3.8,4.076,-.805,-.569,.012)
for j in range(7):cb('EX-S • veneziana',frame,8.804,3.938,-.774+j*.029,.009,.212,.008)
pipe('EX-S • reserva de exaustão ao exterior',inox,[(8.822,3.94,-.71),(9.11,3.94,-.71),(9.11,5.157,-.66),(12.52,5.157,-.66),(12.52,5.157,.5)],.063)
lightAt('Banho inferior',(7.839,4.538,-.866),(8.45,4.018,-2.108),46,1,I,color=(1,.94,.81))
lightAt('Chuveiro inferior',(7.855,3.11,-.763),(8.51,3.253,-2.5),26,.73,I,color=(1,.92,.86))
sc.frame_end=62
fcam(62,'Banho do subsolo | depósito preservado',(7.332,5.108,-1.441),(8.348,3.937,-1.776),13.5,.018)
# Reservas de percurso para projeto, sem dimensionar a instalação.
nets=col('S 23  •  EN e EC | redes separadas em estudo',B)
C=nets
for k,points in Q['redes'].items():pipe('S22 | '+k,copper if k.startswith('EN') else sage22 if k.startswith('EC') else cold,points,.048 if k.startswith('EN') else .035 if k.startswith('EC') else .019)
for k,x,y,m in [('EN',13.8,4.16,copper),('EC',14.95,3.02,sage22)]:
    cyl(k+' | volume reservado',con,x,y,-4.141,3.945,.459,k=32)
    cyl(k+' | tampa',m,x,y,-.199,.098,.495,k=40)
    cyl(k+' | inspeção',frame,x,y,-.106,.019,.323,k=40)
    pipe(k+' | reserva ventilação',m,[(x+.31,y,-.71),(x+.52,y,-.71),(x+.52,y,.43)],.034)
for n in [18,19,23,26]:
    s=scene(n)
    if not any(o.name.startswith('S22 | EN') for o in s.objects):s.collection.children.link(nets)
# Residência transitória independente do portão. Só pode ser usada após aprovação.
apt=col22('Fase 04  •  Quarto, estar e copa reversíveis');C=apt
bed(7.14,1.34,z,1,0,1.38,2,sage22)
cb('Tapete • sisal',sand,9.46,1.44,z+.009,.49,2.283,.018,.008)
for x in [7.85,8.8]:cb('Quadro • par',oak,x,.058,z+1.37,.631,.042,.857,.009)
for x in [7.85,8.8]:cb('Quadro • arte',sage22 if x<8 else copper,x,.084,z+1.37,.557,.017,.788,.006)
# Duas camas paralelas sob a janela, representadas abertas.
for j,(xx,hh) in enumerate([(11.07,.363),(10.204,.086)]):
    cb('Bicama | base',oak,xx,1.31,z+hh,.852,1.97,.104,.013)
    cb('Bicama | colchão',ivory,xx,1.31,z+hh+.113,.812,1.901,.145,.041)
    cb('Bicama | colcha',ochre if j else sage,xx,1.568,z+hh+.197,.82,1.347,.074,.024)
    cb('Bicama | travesseiro',white,xx,.599,z+hh+.225,.596,.363,.132,.066)
    for i in [-1,1]:
        for k in [-1,1]:cb('Bicama | pé',wood,xx+.39*i,1.31+.925*k,z+hh/2,.044,.055,hh)

box('Garagem • barreira estanque a avaliar',con,5.601,9.599,10.08,10.291,z,-.559)
x,X,y,Y=Q['cozinha']
box('Base da copa',sage22,x,X,y+.061,Y,z+.046,z+.856,.008)
for j in range(7):
    u=x+j*.63+.315
    cb('Frente',oak,u,y+.051,z+.454,.621,.034,.772,.004)
    cb('Cava',frame,u,y+.028,z+.769,.314,.018,.019,.004)
box('Tampo',micro,x,X,y,Y,z+.85,z+.901,.016)
cb('Pia',inox,7.32,9.73,z+.902,.69,.453,.031,.013)
cb('Pia • fundo',steel,7.32,9.73,z+.916,.628,.398,.022,.011)
pipe('Bica',inox,[(7.32,9.982,z+.897),(7.32,9.982,z+1.261),(7.32,9.768,z+1.261),(7.32,9.768,z+1.182)],.018)
cb('Indução',frame,8.679,9.708,z+.916,.664,.501,.029,.011)
for i in [-1,1]:cyl('Zona',steel,8.679+i*.15,9.708,z+.932,.003,.115)
cb('Geladeira',ivory,5.961,9.684,z+.903,.708,.683,1.8,.031)
cb('Junta',frame,5.961,9.34,z+1.19,.689,.008,.023)
cb('Lavadora',cer,10.422,9.641,z+.436,.618,.573,.819,.018)
for m,t,r in [(frame,9.339,.238),(silver,9.331,.194),(gran,9.321,.163)]:rod('Lavadora | aro',m,(10.422,t,z+.442),(10.422,t+.029,z+.442),r,k=48)
for j in range(2):cb('Prateleira suspensa',wood,8.118,9.914,z+1.43+j*.382,3.04,.247,.035,.003)
for j in range(8):
    cyl('Cerâmica',pick([sage22,cer,ochre]),6.931+.312*j,9.898,z+1.451+(j%2)*.382,.225,.084,.049)
tab(8.725,7.27,z,1.21,.76)
for i in [-1,1]:
    for j in [-1,1]:chair(8.725+i*.307,7.27+j*.594,z,0,j)
sofa(11.225,7.10,z,2.18,1,0,sage)
cb('Tapete',ivory,10.507,7.106,z+.012,1.851,2.587,.022,.008)
for j in range(16):cb('Trama',sand,10.5,5.941+.155*j,z+.024,1.834,.016,.003)
for x,y in [(9.4,2.31),(7.62,7.67),(10.07,8.86),(6.685,6.474)]:
    lightAt('Fase 04 • luz',(x,y,-.793),(x,y,-2.95),78,2,C,color=(1,.945,.85))
shell=col22('Fase 04  •  Espaços existentes')
select(shell,B,lambda o:not (o.name in rack.objects and xy(o)[0]>7.09) and not (o in group('S 04').objects[:] and xy(o)[0]>5.8 and 6.04<xy(o)[1]<9.81) and not o.name.startswith(('Oficina • folha','Nervura da porta','Trilho | vão')))


# Maquetes de etapa com a mesma objetiva ortogonal. A terra em volta é cortada para expor a base.
deck0=col22('Fase 03  •  Laje, implantação e passagens')
select(deck0,T,lambda o:o.name.startswith('Laje do térreo'))
assert len(deck0.objects)>0
pav=col22('Fase 03  •  Piso de exposição');C=pav
box('Base da maquete',paper,-100,100,-100,100,-3.61,-3.248)
box('Arrimo • borda',con,-.295,12.0,17.346,17.406,-.48,.009)
def phase(num,title,layers,view=None):
    s=variant('%02d   •   '%num+title,layers)
    s.render.resolution_x=1800;s.render.resolution_y=1200
    if view is None:
        s.camera=camera('Fase | '+str(num),(-14.47,34.6,18.85),(4.2,9.18,3.15),s.collection,scale=35.15)
    else:s.camera=camera('Fase | '+str(num),*view[:2],s.collection,lens=view[2],scale=view[3])
    s['Aviso']='Estudo de sequência. Omitidos terreno e elementos auxiliares. Não executar sem projetos e aprovação de cada estado.'
    return s
maquete=col22('Fases  •  Luz de estúdio')
lightAt('Luz • sudoeste',(-8,3,18),(6,8,0),1740,11,maquete,color=(1,.948,.847))
lightAt('Luz • norte',(8,17,13),(6,8,0),1140,9,maquete,color=(1,.962,.914))
# Abertura da escada protegida durante a pausa, acesso pelo lado leste.
cap=col22('Fase 04  •  Fecho temporário da escada e proteção da laje');C=cap
for y in [-.064,4.834]:box('Pórtico • fecho',ivory,4.45,7.15,y-.065,y+.065,0,2.6,.01)
box('Pórtico • lateral',sage22,7.02,7.15,0,4.77,0,2.59)
wall('Fecho do acesso','Y',4.515,0,4.78,0,2.6,[(3.53,4.643,0,2.25),(.56,2.75,1.39,2.27)],ivory,.13)
door('Entrada independente','Y',4.51,3.53,4.643,0,2.25,wood)
window('Luz da escada','Y',4.51,.56,2.75,1.39,2.27,3,solar)
box('Pórtico • cobertura',mat,4.17,7.39,-.45,5.25,2.58,2.75,.02)
box('Passagem de pedestres',anti,-.14,4.458,3.421,4.892,0,.029)
# O passeio fica ao nível do terreno, com a entrada da garagem isolada.
for u in [-.064,11.766]:
    for k in range(13):cb('Proteção coletiva',mat,u,.05+k*1.42,.55,.04,.04,1.1)
    for h0 in [.15,.56,1.1]:bar('Proteção longitudinal',mat,(u,-.01,h0),(u,17.24,h0),.043,.043)
for v in [-.048,17.254]:
    for k in range(9):cb('Montante',mat,k*1.46,v,.55,.04,.04,1.1)
    for h0 in [.15,.56,1.1]:bar('Proteção de borda',mat,(0,v,h0),(11.751,v,h0),.043,.043)
for u in [.27,11.39]:
    for v in [.34,6.03,10.25,16.86]:cb('Espera selada | verificar posição',copper,u,v,.035,.345,.345,.07,.012)
for j in range(3):
    cyl('Espera fechada de rede',sage22 if j else copper,9.34+.191*j,5.51,0,.244,.056)
    cyl('Tampão',mat,9.34+.191*j,5.51,.22,.05,.063)
basecon=col22('Fase 03  •  Concreto de base')
select(basecon,group('S 01'),lambda o:o.name.startswith(('Subsolo','Arrimo','Piso polido')))
phase(41,'03 | Arrimos e piso em corte',[basecon,pav,maquete])
phase(42,'04 | Subsolo para morar em corte',[shell,apt,pav,maquete],((5.9,12.46,25.0),(5.9,8.281,-1.65),34,29.55))
phase(43,'04 | Laje protegida e acesso provisório',[shell,apt,deck0,cap,pav,maquete])
frame22=col22('Fase 05  •  Perfis em estudo e travamento ilustrativo');C=frame22
select(C,group('T 02'),lambda o:o.name.startswith(('Pilar |','Norte • pilar','Norte • viga')))
select(C,group('M 01'),lambda o:o.name.startswith('Viga'))
select(C,group('T 05'),lambda o:o.name.startswith(('Gourmet • coluna','Gourmet • viga','Gourmet • travessa','Gourmet • concreto','Varanda • concreto')))
for u in [0,4.575,7.025,11.7]:
    for v in ([0,3.62,6.09,10.09] if u in (0,11.7) else [0,10.09]):
        ht=h(v)-.16
        cb('Pórtico ilustrativo | alma',steel,u,v,ht/2,.019,.204,ht)
        for k in [-1,1]:cb('Pórtico ilustrativo | mesa',steel,u,v+k*.103,ht/2,.171,.021,ht)
        cb('Base | hipótese de locação',frame,u,v,.018,.30,.34,.036)
for u in [0,11.7]:
    for y,Y in [(0,3.62),(3.62,0)]:bar('Contraventamento esquemático',copper,(u,y,.12),(u,Y,h(Y)-.26),.052,.052)
phase(44,'05 | Pórticos e cobertura',[B,deck0,frame22,group('C 01'),group('C 02'),maquete,pav])
phase(45,'06 | Fechamento e térreo',[B,T,group('M 01'),group('M 02'),group('C 01'),group('C 02'),maquete,pav])
phase(46,'07 | Casa e torre concluídas',[B,T,M,R,pav,maquete])
phase(47,'04 | Copa e sala na antiga oficina',[shell,apt,deck0,group('L 02')],((5.292,5.563,-1.391),(8.94,8.415,-1.699),18.5,None))
sc.name='01   •   R22 PRINCIPAL | Casa de sítio | 62 vistas'
FX.name='07   /   Câmeras fixas   |   1 a 62'
sc['Estudo']='Casa de sítio • Bahia • R22'
sc['Obra']='Cenas 41 a 47 • fase com moradia provisória sujeita a licenciamento. F62 • banho permanente.'
sc['Esgoto']='EN e EC são hipóteses independentes de recalque para o subsolo. Ver folha 40. Não usar B3 nem a rede da garagem.'
geo=json.loads((root/'Fontes/geometria.json').read_text())

geo.update(cenas={s.name[:2]:s.name.split('•')[-1].strip() for s in bpy.data.scenes},fotos={str(t.frame):t.camera.name.split('•')[-1].strip() for t in sc.timeline_markers})
assert 'M3' in geo['fotos']['53'] and 'Suíte 2' in geo['fotos']['45']
assert 'master' in geo['fotos']['17']
assert len(geo['passeio'])==34 and len(geo['fotos'])==62
(out/'Fontes/geometria.json').write_text(json.dumps(geo,ensure_ascii=False,indent=2))
for s in bpy.data.scenes:s.use_fake_user=True
bpy.context.window.scene=sc;sc.frame_set(62);sc.camera=cams[62]
for screen in bpy.data.screens:
    for ar in screen.areas:
        if ar.type=='VIEW_3D':
            sp=ar.spaces.active;sp.use_local_camera=False;sp.camera=sc.camera;sp.clip_end=700
            sp.overlay.show_overlays=False;sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
            sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=6
bpy.context.view_layer.update()
for tx in bpy.data.texts:
    if 'LEIA-ME' in tx.name:
        tx.clear();tx.name='LEIA-ME • R22'
        tx.write('CASA DE SÍTIO     /     R22     •     Estudo preliminar em metros\n\n')
        tx.write('Use o seletor de cenas. Na 01, digite o quadro da vista e use o 0 numérico para olhar pela câmera.\nA cena 08 é um passeio para a prévia no Blender. Use a barra de espaço. Não há vídeo exportado.\n')
        tx.write('F62 | Banho permanente do subsolo. Cenas 41–47 | Construção e moradia provisória, mediante autorização. F10 e F47 | Despensa fechada. F41 | Escada livre. F48 e F49 | Lago e horta. F50 | Ducha aberta. B2H é uma espera tampada.\n')
        tx.write('F60 | Suíte 1. F20 e F58 | Escritório com três telas. F14, F23 e F59 | Cinema e blackout. Ocultar M 21 para recolher a tela.\nF53 | M3 em Q3. F57 | Central do subsolo. F61 | Registros gerais. 29 | Corte de B3. 30 | Linhas até a frente norte.\nF51 e F52 | Jardim de chuva e dissipador. Cenas 27 e 28 | Lâmina e percurso. '+sc['Água']+'\n')
        tx.write('Cobertura | S16, S31, S32, F54 e F55. '+sc['Cobertura']+'\n')
        tx.write('S34 | Laranja = reserva, marfim = circuito. DPS em azul. F56 e F57 | Patamar e casa técnica. Cenas 33 a 35 | serviço, setores e rotas. '+sc['Elétrica']+'\n')
        tx.write('Closets e despensa em reboco branco. Espelho de corpo inteiro no closet master à direita da entrada do quarto.\n')
        tx.write('Entrada com dois pilares de pedra e duas lanternas. Sem travessa superior.\n'+sc['Banheiros']+'\n'+sc['Esgoto']+'\n')
        tx.write('O acesso técnico, a estrutura e as instalações requerem projetos executivos. Consulte Abrir.html e Projeto.md.\n\n')
        for k,v in sorted(geo['cenas'].items()):tx.write(k+'     '+v+'\n')
        for k,v in sorted(geo['fotos'].items(),key=lambda x:int(x[0])):tx.write('F%02d    '%int(k)+v+'\n')
assert len(bpy.data.scenes)==47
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


if "--ci" in sys.argv or "--fotos" in sys.argv:render10(([102,141,142,143,144,145,146,147,19,136] if '--ci' in sys.argv else [62,102,141,142,143,144,145,146,147,19,136,118,119,123,126]),True)
