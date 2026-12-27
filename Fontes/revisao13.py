"""R13 • abrir a R12 original pelo Blender em segundo plano. Usa as funções da base R11."""
import bpy,json,sys,random,time,math
from math import *
from mathutils import Vector,Matrix
from pathlib import Path
root=Path(bpy.data.filepath).resolve().parent
src=root/'R11/Fontes'
W=Path(__file__).resolve().parent;out=W/'out' if W.name=='13' else W.parent/'Recriacao13'
assert bpy.app.background and len(bpy.data.scenes)==26
for sub in ['Fontes','Perspectivas']:(out/sub).mkdir(parents=True,exist_ok=True)
t0=time.time();random.seed(721);U=random.uniform;pick=random.choice
sc=next(s for s in bpy.data.scenes if s.name.startswith('01 '));bpy.context.window.scene=sc
assert 'R12' in sc.name
B,T,M,R,L,I,FX,LL,HS=list(sc.collection.children)[:9]
base=(src/'Base/casa.py').read_text().splitlines();defs=(src/'revisao.py').read_text().splitlines()
for a,b in [(16,40),(43,64)]:exec('\n'.join(defs[a-1:b]),globals())
def group(n):return next(g for g in bpy.data.collections if g.name.startswith(n+' '))
def resize(o,d):
    for j,v in enumerate(d):
        if v:o.dimensions[j]=v
def mv(o,p,q,a):
    rot=Matrix.Rotation(a,3,'Z')
    o.location=V(q)+rot@(o.location-V(p));o.rotation_euler=(rot@o.rotation_euler.to_matrix()).to_euler()
I=group('06');FX=group('07');T=group('02');M=group('03');tour=scene(8)
plaster=mt['21  Reboco | pintura branca fosca'];lac=mt['21  Interior dos nichos | branco acetinado'];fita=next(x for x in mt if 'Fita | led difuso' in x.name)
# A prumada de recalque acompanha o eixo da parede lateral
o=next(o for o in group('L 16').objects if o.name.startswith('B1 | percurso'))
for p in o.data.splines[0].points:
    if abs(p.co.x-5.15)<.01:p.co.x=4.575
o.name='B1 | recalque lateral • parede da escada'
o['Estudo']='Reservar passagem e inspeção na lateral. Conferir lajes e estrutura.'
# Prumadas de distribuição também para a lateral do vão
for item in list(bpy.data.objects):
    if item.name.startswith('Prumada • água'):
        item.location.y=-.223 if item.location.x<4.85 else -.356
        item.location.x=4.575
    elif item.name.startswith('Boiler • rede'):
        x=item.location.x;C=group('04')
        pipe('Boiler | ligação lateral',item.data.materials[0],[(4.575,.223 if x<4.85 else .356,7.98),(x,.223 if x<4.85 else .356,7.98),(x,.89,7.98)],.028)
        drop(item)
# Despensa independente, Q1 mantido. Porta de correr fechada pela face interna
C=group('T 13');C.name='T 13   •   Despensa fechada | reboco branco'
for o in list(C.objects):
    o.location.x=1.16+(o.location.x-.016)*3.32/4.468
    o.location.y=-5.369+(o.location.y+5.369)*.45/.578
    o.scale.x*=3.32/4.468;o.scale.y*=.45/.578
box('Despensa | lateral rebocada',plaster,1.03,1.15,5.35,6.94,0,2.745,.004)
for a,b,z in [(1.15,1.46,0),(2.42,4.50,0),(1.46,2.42,2.16)]:
    box('Despensa | frente rebocada',plaster,a,b,6.82,6.94,z,2.745,.004)
box('Despensa | fundo claro',plaster,1.15,4.5,5.355,5.368,0,2.745)
box('Despensa | retorno claro',plaster,4.488,4.50,5.369,6.82,0,2.745)
for x in [1.479,2.401]:cb('Despensa | batente',frame,x,6.881,1.088,.038,.132,2.176,.004)
cb('Despensa | trilho embutido',steel,2.422,6.767,2.224,2.117,.075,.077,.005)
cb('Despensa | porta fechada de correr',oak,1.94,6.779,1.097,1.031,.048,2.165,.005)
for y in (6.753,6.805):cb('Despensa | pega cava',brass,1.581,y,1.062,.047,.005,.257,.003)
for x in (1.701,1.974,2.247):cb('Despensa | veio',wood,x,6.804,1.097,.004,.004,2.138)
cb('Despensa | guia superior',oak,1.941,6.89,2.169,.981,.136,.061,.005)
lamp('Despensa | luz interna',2.851,6.225,2.404,51,1.44,(1,.946,.867))
# Mesa de café, dois lugares nas cabeceiras
for o in list(group('T 08').objects):
    x,y,z=o.location
    if not(1<x<3.7 and -8.7<y<-6.1):continue
    if o.name.startswith(('Tampo','Pés | mesa')):
        o.location.x=2.33;o.location.y=-8.21;o.scale.x*=1/1.2;o.scale.y*=.6/.8
    elif o.name.startswith(('Assento','Espaldar','Cadeira • pés')):drop(o)
for o in group('T 11').objects:
    if 1<o.location.x<3.7 and -8.7<o.location.y<-6.1:o.location+=Vector((.23,-.76,0))
C=group('T 08')
for x in [1.66,3.0]:
    cyl('Banco da cozinha | assento',oak,x,8.21,.439,.065,.19)
    for i in range(3):
        a=2*pi*i/3
        rod('Banco da cozinha | pé',frame,(x+.167*cos(a),8.21+.167*sin(a),.003),(x+.095*cos(a),8.21+.095*sin(a),.415),.018)
# Social C e suíte 3. Manter ralos e afastar as duas lâminas dos chuveiros
for o in group('T 15').objects:
    if o.name.startswith(('Banhos | painel fixo','Banhos | perfil de vidro')):
        o.location.x=8.205 if o.location.x<9 else 10.595
    if o.name.startswith('Banhos | piso do box'):
        o.location.x=7.655 if o.location.x<9 else 11.145;o.location.y=-8.4875
        resize(o,(1.10,1.155,None))
# Alternativa B preservada, uma única cuba e box maior
C=group('T 14');C.name='T 14   •   B | social único • uma cuba'
for o in list(C.objects):
    if abs(o.location.x-8.39)<.002 and -o.location.y<8.5:drop(o);continue
    if o.name.startswith('Bancada suspensa • duas'):o.name='Social B | bancada com uma cuba'
    if o.name.startswith('Box | piso'):
        resize(o,(1.40,1.55,None));o.location.x=11;o.location.y=-8.675
    if o.name.startswith(('Box | painel','Box | perfil')):o.location.x=10.304
for o in list(group('HS B').objects):
    if 'B • segunda cuba' in o.name:drop(o)
    elif 'B • cubas' in o.name:o.name=o.name.replace('B • cubas','B • lavatório')
# Ducha do casal. Parede de fundo, acesso contínuo pelo lado da banheira
C=group('M 10')
for o in list(C.objects):
    if o.name.startswith(('Ducha | divisória','Ducha | soleira','Ducha | fixo frontal','Ducha | perfil','Ducha da suíte | piso')):drop(o);continue
    if o.location.x>2.48 and o.name.startswith(('Ducha •','Fixação de ducha','Misturador','Apoio para frascos','Frasco','Tampa')):
        mv(o,(3.13,.68,2.95),(2.61,.07,2.95),pi/2)
box('Ducha aberta | piso mineral',wet,1.70,3.20,.015,1.565,2.953,2.957,.001)
box('Ducha aberta | único vidro fixo',clear,2.50,3.19,1.55,1.562,2.958,4.998,.003)
cb('Ducha aberta | canaleta',inox,2.845,1.556,2.97,.694,.019,.022,.002)
cb('Ducha aberta | perfil',inox,3.181,1.556,3.978,.02,.022,2.04,.002)
# Horta. Ramal de estudo em espera, independente do potável
C=group('L 16')
pipe('B2H | previsão de gotejo bloqueada',cold,[(-3.8,13,-.83),(-4.46,12.21,-.83),(-4.47,11.71,-.83),(-4.47,11.71,.241)],.018)
cyl('B2H | espera tampada',brass,-4.47,11.71,.251,.083,.035)
cb('B2H | registro fechado',red,-4.47,11.71,.292,.168,.03,.022,.005)
# Câmeras
exec('\n'.join(defs[289:299]),globals())
sc.frame_end=50;FX.name='07   /   Câmeras fixas | 1 a 50'
fcam(10,'Cozinha | despensa fechada',(4.157,9.265,1.589),(1.551,7.469,1.206),15.1,.042)
fcam(17,'Suíte | banho de casal e ducha aberta',(3.232,2.922,4.552),(1.55,.972,3.923),14.4,.035)
fcam(47,'Despensa | circulação interna',(4.269,6.504,1.532),(2.089,5.82,1.252),15.42,.012)
fcam(48,'Lago | dos fundos para a casa',(-6.573,-10.86,1.675),(.418,-1.502,1.768),22.8,.06)
fcam(49,'Horta | canteiros e varanda gourmet',(-11.551,11.15,1.781),(-4.019,5.232,.913),20,.05)
fcam(50,'Suíte | uma lâmina de vidro',(.609,2.906,4.424),(2.741,.946,4.071),19.7,.017)
for k in [10,11,12,13,23,24,25,26]:
    s=scene(k);s.name=s.name[:9]+'ALT | '+s.name.split('•')[-1].strip()
sc.frame_set(45);sc.camera=cams[45]
bpy.context.view_layer.update()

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
exec('\n'.join(defs[400:423]).replace('24,10,8','24,10,34,8').replace('20,21,27','20,21,35,36,27').replace('12,13,14,15,16,25','12,29,13,30,31,32,14,15,33,16,25'),globals())
print(toc,flush=True)


sc.name='01   •   R13 PRINCIPAL | Social + Suíte 3 | 50 vistas'
sc['Estudo']='Casa de sítio • Bahia • R13'
sc['Visita']='08 • câmera única • 33 trechos'
sc['Banheiros']='C + I em uso. F28 Social 1, F29 suíte 3. F17, F36 e F43–44 suíte master. Alternativas A 10/12, B 24/25 e D 11/13.'
sc['Esgoto']='17 e 22 • TEvap. 18 • rede geral. 19 • C + I. 23 • A + D. 26 • B + I. Traçados de estudo.'
geo=json.loads((root/'Fontes/geometria.json').read_text())
geo.update(passeio=toc,cenas={s.name[:2]:s.name.split('•')[-1].strip() for s in bpy.data.scenes},fotos={str(t.frame):t.camera.name.split('•')[-1].strip() for t in sc.timeline_markers})
assert len(toc)==33 and len(geo['fotos'])==50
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
        tx.clear();tx.name='LEIA-ME • R13'
        tx.write('CASA DE SÍTIO     /     R13     •     Estudo preliminar em metros\n\n')
        tx.write('Use o seletor de cenas. Na 01, digite o quadro da vista e use o 0 numérico para olhar pela câmera.\nA cena 08 é um passeio para a prévia no Blender. Use a barra de espaço. Não há vídeo exportado.\n')
        tx.write('F10 e F47 | Despensa fechada. F41 | Escada livre. F48 e F49 | Lago e horta. F50 | Ducha aberta. B2H é uma espera tampada.\n')
        tx.write('Closets e despensa em reboco branco. Espelho de corpo inteiro no closet master à direita da entrada do quarto.\n')
        tx.write('Entrada com dois pilares de pedra e duas lanternas. Sem travessa superior.\n'+sc['Banheiros']+'\n'+sc['Esgoto']+'\n')
        tx.write('O acesso técnico, a estrutura e as instalações requerem projetos executivos. Consulte Abrir.html e Projeto.md.\n\n')
        for k,v in sorted(geo['cenas'].items()):tx.write(k+'     '+v+'\n')
        for k,v in sorted(geo['fotos'].items(),key=lambda x:int(x[0])):tx.write('F%02d    '%int(k)+v+'\n')
bpy.context.preferences.filepaths.save_version=0
if W.name!='13':assert not (out/'Casa-Sitio.blend').exists(),'Guarde a recriação anterior antes de continuar'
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

if '--fotos' in sys.argv:render10(list(range(1,51))+[100+i for i in range(2,27) if i!=8],True)
