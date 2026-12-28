"""R16 • abrir a R15 original pelo Blender em segundo plano. Usa as funções da base R11."""
import bpy,json,sys,random,time,math
from math import *
from mathutils import Vector,Matrix
from pathlib import Path
root=Path(bpy.data.filepath).resolve().parent
src=root/'R11/Fontes'
W=Path(__file__).resolve().parent;out=W.parent/'Recriacao16'
assert bpy.app.background and len(bpy.data.scenes)==30
for sub in ['Fontes','Perspectivas']:(out/sub).mkdir(parents=True,exist_ok=True)
t0=time.time();random.seed(721);U=random.uniform;pick=random.choice
sc=next(s for s in bpy.data.scenes if s.name.startswith('01 '));bpy.context.window.scene=sc
assert 'R15' in sc.name
B,T,M,R,L,I,FX,LL,HS=list(sc.collection.children)[:9]
base=(src/'Base/casa.py').read_text().splitlines();defs=(src/'revisao.py').read_text().splitlines()
for a,b in [(16,40),(43,64)]:exec('\n'.join(defs[a-1:b]),globals())
def group(n):return next(g for g in bpy.data.collections if g.name.startswith(n+' '))
I=group('06');FX=group('07');L=group('05');tour=scene(8)
P=json.loads((W/'R16.json').read_text())
# Todas as coordenadas usam a convenção da planta, antes da inversão de Y pelo Blender.
A=P['acesso'];Z=A['cota'];x0,x1,y0,y1=A['patamar'];gx,gX,gy=A['portao']
enam=mt['20  Aço | verde profundo'];zinc=mt['20  Zinco | degraus'];och=mt['20  Marcador | âmbar']
def post(n,m,x,y,z,Z,w=.044):return cb(n,m,x,y,(z+Z)/2,w,w,Z-z,.004)
gA=child(R,'C 06')
for o in list(gA.objects):
    if o.name.startswith(('Patamar •','Guarda-corpo |','Rodapé | contenção','Corrimão do patamar')):drop(o)
landing=col('C 07   •   Patamar ampliado | portão de serviço',R)
group('MT 02').children.link(landing)
for y in (-.918,-2.189):cb('Patamar • bordo',enam,(x0+x1)/2,y,Z-.088,5.50,.098,.126,.005)
for x in (4.68,5.537,6.456,7.466,8.32,9.18,10.025):
    cb('Patamar • viga',enam,x,-1.532,Z-.133,.079,1.534,.173,.004)
    if x>7.54:
        cb('Apoio | reserva na estrutura',enam,x,-.188,6.624,.179,.075,.582,.007)
        bar('Consolo oeste | estudo',enam,(x,-.223,6.413),(x,-2.208,7.412),.084,.087)
a=Batch()
for j in range(157):
    x=x0+.035*j;a.box(x,x+.014,y0,y1,Z-.05,Z)
for j in range(12):
    y=-2.224+j*.131;a.box(x0,x1,y,y+.012,Z-.048,Z-.017)
a.end('Patamar • piso metálico vazado',zinc,.0015)
def gard(x,y,x1,y1):
    p=Vector((x,y,Z));q=Vector((x1,y1,Z));d=q-p;nt=ceil(d.length/.97)
    bar('Rodapé | contenção',enam,p+Vector((0,0,.071)),q+Vector((0,0,.071)),.036,.14)
    for k in range(nt+1):
        a=p+d*k/nt;post('Guarda-corpo | pilar',enam,a.x,a.y,Z,Z+1.115)
    for k in range(1,ceil(d.length/.105)):
        a=p+d*k/ceil(d.length/.105);cyl('Guarda-corpo | varão',enam,a.x,a.y,Z+.14,.972,.009)
    ln('Corrimão do patamar',enam,(*p[:2],Z+1.124),(*q[:2],Z+1.124),.029)

for seg in [(4.64,-.82,4.64,-2.208),(10.07,-.82,10.07,-2.208),(4.64,-2.208,5.126,-2.208),(5.895,-2.208,10.07,-2.208),(7.622,-.8,gx-.026,-.8),(gX+.026,-.8,10.07,-.8)]:gard(*seg)
# Folha deslizante sobreposta pelo lado do patamar. Livre do vão da porta da torre.
for z in (Z+.115,Z+.63,Z+1.094):bar('Portão oeste | travessa',och,(gx-.04,-.877,z),(gX+.036,-.877,z),.041,.048)
for j in range(11):post('Portão oeste | gradil',och,gx-.024+j*.0948,-.877,Z+.094,Z+1.115,.035 if j in (0,10) else .014)
cb('Portão oeste | rodapé',och,9.43,-.877,Z+.132,.965,.037,.15,.004)
cb('Portão oeste | fechadura',enam,gX-.065,-.907,Z+.881,.101,.068,.188,.01)
cyl('Portão oeste | miolo',brass,gX-.065,-.938,Z+.886,.029,.018)
for z in (.19,1.044):cb('Guia de recolhimento',zinc,8.29,-.841,Z+z,1.28,.043,.047,.004)
C=col('C 08   •   Manutenção | piso e sinalização indicativos',R)
offset=Z-h(y1)
for i,(x,X,y,Y) in enumerate(A['passarelas']):
    n=['P1','T1','P2','T2','P3','T3'][i]
    a=Batch()
    # As longarinas representam reserva de espaço, sem fixar sobre a telha.
    for j in range(ceil((X-x)/.035)):
        u=x+j*.035
        a.box(u,min(u+.015,X),y,Y,roof(offset-.024),roof(offset))
    for j in range(ceil((Y-y)/.093)):
        v=y+j*.093
        a.box(x,X,v,min(v+.011,Y),roof(offset-.026),roof(offset-.009))
    if i%2==0:
        for u in (x+.017,X-.017):a.box(u-.017,u+.017,y,Y,roof(.145),roof(offset+.001),1)
        for u in (x+.14,X-.14):a.box(u-.017,u+.017,y,Y,roof(.141),roof(offset-.024),2)
    else:
        for v in (y+.016,Y-.016):a.box(x,X,v-.016,v+.016,roof(.145),roof(offset+.001),1)
        for v in (y+.14,Y-.14):a.box(x,X,v-.017,v+.017,roof(.141),roof(offset-.024),2)
        for u in [x+.09,X-.09]:
            for j in range(5):a.box(u-.052,u+.052,y+.06+j*.17,y+.168+j*.17,roof(offset),roof(offset+.002),1)
    o=a.end(n+' | grelha antiderrapante • estudo',[zinc,och,enam])
    o['Aviso']='Prever proteção contínua contra quedas e suportes estruturais antes do uso. Não pisar fora do piso.'
geo=json.loads((root/'Fontes/geometria.json').read_text())
C=child(R,'C 03')
els={e[0]:e for e in geo['elementos'] if e[0].startswith('FV •')}
assert len(els)==len(A['modulos'])==51
for i,(name,(x,X,y,Y)) in enumerate(zip(sorted(els),A['modulos'])):
    e=els[name];o=C.objects[name]
    e[1:]=[round((x+X)/2,6),round((y+Y)/2,6),x,X,y,Y]
    if i<46:
        o.location.x=e[1];o.location.y=-e[2];o.location.z=h(e[2])+.1925
    else:
        a=Batch()
        a.box(x,X,y,Y,roof(.211),roof(.25),0)
        a.box(x+.018,X-.018,y+.019,Y-.019,roof(.25),roof(.256),1)
        for q in range(1,13):
            xx=x+.018+q*(X-x-.036)/13
            a.box(xx-.002,xx+.002,y+.019,Y-.019,roof(.256),roof(.257),2)
        for q in range(1,6):
            yy=y+.019+q*(Y-y-.038)/6
            a.box(x+.018,X-.018,yy-.002,yy+.002,roof(.256),roof(.257),2)
        for q in (x+.32,X-.32):a.box(q-.025,q+.025,y+.024,Y-.024,roof(.128),roof(.211),3)
        tmp=a.end('R16 | paisagem',[silver,pv,grid,steel])
        o.data=tmp.data;o.location=tmp.location;drop(tmp)
    o['Wp']=600
exec('\n'.join(defs[289:299]),globals())
sc.frame_end=55
sc.name='01   •   R16 PRINCIPAL | Social + Suíte 3 | 55 vistas'
sc['Estudo']='Casa de sítio • Bahia • R16'
sc['Cobertura']='Patamar de 5,50 × 1,49 m. Portão oeste e faixas de 0,90 m. Folhas 05, 11 e 23. Anteprojeto, sem liberação de uso.'
fcam(54,'Torre | extensão oeste e portão',(12.86,-7.44,11.53),(7.62,-.78,8.09),33)
fcam(55,'Passarela | primeira travessa e coletores',(9.455,1.626,8.835),(7.41,6.497,6.362),22)
def recam(n,p,q,lens=32,scale=None):
    o=scene(n).camera;o.location=V(p);o.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler()
    if scale:o.data.ortho_scale=scale
    else:o.data.lens=lens
recam(16,(4.35,-7.88,10.106),(7.15,-.81,8.12),32)
recam(20,(14.07,-15.31,8.12),(6.746,-.531,4.72),scale=12.92)
recam(21,(11.77,-10.32,11.871),(7.15,.145,8.26),scale=10.37)
for n,title,p,q,sz in [(31,'Cobertura | acesso e três travessas',(32,8.58,52),(5.85,8.58,6.5),25.15),(32,'Patamar | torre e saída oeste',(16.27,-6.31,14.25),(7.245,.114,8.01),11.21)]:
    s=variant('%02d   •   '%n+title,[R]);s.world=scene(14).world
    s.camera=camera(title,p,q,s.collection,scale=sz)
    for j,pt in enumerate([(-2,-6,21),(13,10,20)]):
        lightAt('Luz de estudo',pt,q,[3700,1800][j],9,s.collection,color=(1,.955,.872))
    s['Acesso']=sc['Cobertura']


geo.update(cenas={s.name[:2]:s.name.split('•')[-1].strip() for s in bpy.data.scenes},fotos={str(t.frame):t.camera.name.split('•')[-1].strip() for t in sc.timeline_markers})
assert len(geo['passeio'])==34 and len(geo['fotos'])==55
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
        tx.clear();tx.name='LEIA-ME • R16'
        tx.write('CASA DE SÍTIO     /     R16     •     Estudo preliminar em metros\n\n')
        tx.write('Use o seletor de cenas. Na 01, digite o quadro da vista e use o 0 numérico para olhar pela câmera.\nA cena 08 é um passeio para a prévia no Blender. Use a barra de espaço. Não há vídeo exportado.\n')
        tx.write('F10 e F47 | Despensa fechada. F41 | Escada livre. F48 e F49 | Lago e horta. F50 | Ducha aberta. B2H é uma espera tampada.\n')
        tx.write('F53 | Painel. 29 | Corte de B3. 30 | Linhas até a frente norte.\nF51 e F52 | Jardim de chuva e dissipador. Cenas 27 e 28 | Lâmina e percurso. '+sc['Água']+'\n')
        tx.write('Cobertura | S16, S31, S32, F54 e F55. '+sc['Cobertura']+'\n')
        tx.write('Closets e despensa em reboco branco. Espelho de corpo inteiro no closet master à direita da entrada do quarto.\n')
        tx.write('Entrada com dois pilares de pedra e duas lanternas. Sem travessa superior.\n'+sc['Banheiros']+'\n'+sc['Esgoto']+'\n')
        tx.write('O acesso técnico, a estrutura e as instalações requerem projetos executivos. Consulte Abrir.html e Projeto.md.\n\n')
        for k,v in sorted(geo['cenas'].items()):tx.write(k+'     '+v+'\n')
        for k,v in sorted(geo['fotos'].items(),key=lambda x:int(x[0])):tx.write('F%02d    '%int(k)+v+'\n')
assert len(bpy.data.scenes)==32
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


if '--previa' in sys.argv:render10([131,132,116,54,55])
if '--ci' in sys.argv or '--fotos' in sys.argv:render10([131,132,54,55,105,115,116,120,121,106,107,6,22,48,2,4,21,25,27,49],True)
