"""R17 • abrir a R16 original pelo Blender em segundo plano. Usa as funções da base R11."""
import bpy,json,sys,random,time,math
from math import *
from mathutils import Vector,Matrix
from pathlib import Path
root=Path(bpy.data.filepath).resolve().parent
src=root/'R11/Fontes'
W=Path(__file__).resolve().parent;out=W.parent/'Recriacao17'
assert bpy.app.background and len(bpy.data.scenes)==32
for sub in ['Fontes','Perspectivas']:(out/sub).mkdir(parents=True,exist_ok=True)
t0=time.time();random.seed(721);U=random.uniform;pick=random.choice
sc=next(s for s in bpy.data.scenes if s.name.startswith('01 '));bpy.context.window.scene=sc
assert 'R16' in sc.name
B,T,M,R,L,I,FX,LL,HS=list(sc.collection.children)[:9]
base=(src/'Base/casa.py').read_text().splitlines();defs=(src/'revisao.py').read_text().splitlines()
for a,b in [(16,40),(43,64)]:exec('\n'.join(defs[a-1:b]),globals())
def group(n):return next(g for g in bpy.data.collections if g.name.startswith(n+' '))
I=group('06');FX=group('07');L=group('05');tour=scene(8)
P=json.loads((W/'R17.json').read_text())
E=P['eletrica'];H=P['agua']['servico']
enam=mt['20  Aço | verde profundo'];zinc=mt['20  Zinco | degraus'];och=mt['20  Marcador | âmbar']
navy=material('17 | Marinho elétrico','284455',.33,.18)
azul=material('17 | Serviço H17','17759e',.32,.23)
ivory=material('17 | Isolante marfim','edece6',.44)
terra=material('17 | Sinal de corte','b64223',.34,.06)
def tag(n,t,pos,size,m=navy,rot=pi):
    d=bpy.data.curves.new(n,'FONT');d.body=t;d.size=size;d.align_x='CENTER';d.align_y='CENTER';d.extrude=.00045;d.materials.append(m)
    o=obj(n,d,pos);o.rotation_euler=(pi/2,0,rot);return o
# A face sul fica voltada para o patamar. Os equipamentos têm conduítes independentes.
service=col('C 09   •   H17 e E17 | patamar sul',R)
x,y,z=H['H17'];u,_,w=E['E17']
cb('H17 | espelho de proteção',navy,x,-.768,z,.322,.044,.474,.018)
cb('H17 | placa',azul,x,-.794,z+.156,.297,.013,.089,.005)
tag('H17 | letras','H17   /   ÁGUA',(x,-.804,z+.158),.034,ivory)
rod('H17 | luva',inox,(x,-.786,z),(x,-.888,z),.044,k=48)
rod('H17 | registro',brass,(x,-.841,z),(x,-.979,z),.035,k=48)
cyl('H17 | haste',brass,x,-.936,z,.079,.014)
cb('H17 | alavanca',azul,x,-.935,z+.084,.157,.033,.021,.006)
cyl('H17 | conexão',brass,x,-.975,z-.076,.107,.031)
cyl('H17 | prevenção de refluxo a especificar',inox,x,-.975,z-.139,.063,.036,k=48)
for zz in (-.145,-.096,-.082):cyl('H17 | anel',dark,x,-.975,z+zz,.009,.037)
cyl('H17 | engate com tampa',azul,x,-.975,z-.187,.05,.024,k=36)
cb('E17 | caixa estanque',ivory,u,-.828,w,.322,.152,.486,.018)
cb('E17 | junta',dark,u,-.904,w,.309,.014,.453,.006)
cb('E17 | face',ivory,u,-.916,w,.293,.018,.437,.007)
cb('E17 | visor',navy,u,-.929,w+.166,.273,.012,.072,.003)
tag('E17 | letras','E17   /   C17',(u,-.939,w+.165),.034,ivory)
rod('E17 | base do comando',och,(u,-.933,w+.049),(u,-.953,w+.049),.059,k=44)
cb('E17 | comando local',terra,u,-.974,w+.049,.024,.051,.088,.007)
rod('E17 | tomada externa com PE',(navy),(u,-.925,w-.107),(u,-.976,w-.107),.078,k=48)
rod('E17 | tampa vedada',enam,(u,-.968,w-.107),(u,-.994,w-.107),.085,k=48)
ln('E17 | dobradiça',inox,(u-.079,-.982,w-.029),(u+.079,-.982,w-.029),.009)
cb('E17 | aba de abertura',enam,u,-.986,w-.188,.067,.04,.019,.004)
cb('E17 | cobertura',navy,u,-.906,w+.298,.426,.342,.019,.004)
for t in (-1,1):
    cb('E17 | anteparo lateral',navy,u+t*.204,-.91,w,.015,.323,.586,.003)
for i in [-1,1]:
    for j in [-1,1]:rod('E17 | fecho',inox,(u+i*.121,-.924,w+j*.11),(u+i*.121,-.935,w+j*.11),.008)
cb('H17 | separador de respingos',zinc,5.461,-.901,8.707,.018,.298,.946,.005)
for o in list(service.objects):o['Condição']='Estudo de posição. Não direcionar jatos a equipamentos elétricos ou módulos.'
# O desenho dos percursos só é exibido na cena de estudo, sem ocupar os interiores.
rotas=bpy.data.collections.new('EL 17   •   Alimentação de E17 e H17 | rotas indicativas')
C=rotas
pipe('H17 | alimentação B4 independente',azul,H['rota'],.025)
pipe('E17 | eletroduto exclusivo C17',och,E['rota17'],.022)
qx,qy,qz=E['QDG'];vx,vy,vz=E['QFV']
pump=col('L 29   •   B4 | serviço da torre',L)
xx,yy,zz=H['rota'][0]
cyl('B4 | bomba submersível de pressão',azul,xx,yy,-1.84,.51,.099,k=48)
cyl('B4 | tampa',inox,xx,yy,-1.33,.066,.098,.032,k=48)
for i in range(6):cyl('B4 | captação',inox,xx,yy,-1.82+i*.024,.011,.103,k=44)
cyl('B4 | retenção',brass,xx,yy,-1.19,.124,.042)
cyl('B4 | saída',azul,xx,yy,-1.27,.68,.025)
if pump.name not in scene(14).collection.children:scene(14).collection.children.link(pump)
# Painel no corredor, sobre a face seca externa da despensa.
qd=col('EL 01   •   QDG | circulação do térreo',T)
cb('QDG | corpo',navy,qx+.088,qy,qz,.176,1.035,1.234,.021)
cb('QDG | aro',zinc,qx+.17,qy,qz,.03,1.014,1.208,.013)
cb('QDG | porta',ivory,qx+.198,qy,qz,.044,.986,1.178,.012)
cb('QDG | fechadura',dark,qx+.232,qy+.412,qz,.024,.05,.128,.006)
cb('QDG | placa',navy,qx+.224,qy,qz+.39,.014,.763,.12,.004)
tag('QDG | identificação','QDG   /   REDE  +  SOLAR',(qx+.234,qy,qz+.39),.043,ivory,pi/2)
cb('QDG | fontes',och,qx+.224,qy,qz+.275,.015,.763,.085,.004)
tag('QDG | alerta','ATENÇÃO   /   MÚLTIPLAS FONTES',(qx+.235,qy,qz+.275),.031,navy,pi/2)
for i in range(7):cb('QDG | friso',zinc,qx+.221,qy-.26,qz-.43+i*.024,.007,.268,.009,.002)
fv=col('EL 02   •   Interface solar | reserva na fachada oeste',T)
cb('QFV | proteção CA',ivory,vx+.119,vy+.373,vz,.238,.43,.643,.016)
cb('FV | inversor a especificar',zinc,vx+.154,vy-.226,vz,.308,.643,.874,.022)
cb('FV | display',navy,vx+.312,vy-.226,vz+.067,.02,.352,.136,.006)
tag('FV | identificação','INV    /    FV',(vx+.329,vy-.226,vz+.067),.041,ivory,pi/2)
cb('QFV | placa',enam,vx+.242,vy+.373,vz+.17,.015,.337,.098,.005)
tag('QFV | identificação','QFV  /  CA',(vx+.253,vy+.373,vz+.17),.029,ivory,pi/2)
cb('QFV | abrigo em estudo',enam,vx+.268,vy,vz+.57,.643,1.453,.035,.004)
def studio17(n,title,groups,p,q,sz,lamps):
    s=variant('%02d   •   '%n+title,groups);s.world=scene(14).world
    s.camera=camera(title,p,q,s.collection,scale=sz)
    for pt,power,size in lamps:lightAt('Estudo | luz difusa',pt,q,power,size,s.collection,color=(1,.965,.904))
    return s
a=studio17(33,'H17 e E17 | pontos de serviço',[service],(5.78,-3.87,9.21),(5.49,-.83,8.744),2.21,[((5,-2.6,10.3),72,2),((6.7,-2,8.2),23,1)])
C=col('33  /  Parede de referência',a.collection)
cb('Torre | plano de fundo',micro,5.49,-.675,8.75,3.5,.146,2.38)
# Maquete funcional. As larguras não são especificação DIN.
panel=studio17(34,'QDG | identificação dos setores',[],(5,-3.8,1.41),(5,0,1.41),2.488,[((4.7,-2.15,2.96),104,2),((6.34,-1.22,1.29),34,1.44)])
C=col('34  /  QDG | frente ilustrativa',panel.collection)
cb('QDG | fundo',navy,5,.09,1.41,1.723,.18,1.29,.019)
cb('QDG | recorte',zinc,5,.0,1.41,1.647,.02,1.225,.008)
for i,t in enumerate(['GERAL','DPS  /  CA','SOLAR','RESERVA']):
    r=5.595-i*.397
    cb('QDG | setor '+t,och if i in (1,2) else enam,r,-.04,1.893,.371,.07,.135,.005)
    tag('QDG | '+t,t,(r,-.079,1.893),.042,ivory if i not in (1,2) else navy)
for i,c in enumerate(E['circuitos']):
    r=5.658-(i%6)*.263;z=1.72-(i//6)*.153
    cb(c['id']+' | '+c['uso'],ivory,r,-.054,z,.246,.102,.14,.005)
    cb('Comando | representação',och if c['reserva'] else azul if c['tipo']=='B' else navy,r+.053,-.123,z,.093,.044,.067,.004)
    tag('Identificação | '+c['id'],c['id'],(r-.054,-.11,z),.043)
tag('Referência','QDG     /     ESTUDO DE SETORES     •     SEM ESCALA DE MÓDULOS',(5,-.042,.848),.031)
# Corte isométrico. As redes de estudo aparecem sem paredes, separadas do modelo de arquitetura.
paths=studio17(35,'Torre | dois percursos independentes',[rotas,pump,service,qd],(30,27,18),(0,6.4,3.8),24,[((11,4,15),3100,8),((-8,7,8),1350,5)])
C=col('35  /  Referências espaciais',paths.collection)
for z in [0,2.95,7.59]:
    bounds=(4.05,7.6,-.75,2.5) if z>7 else (0,11.7,0,10.05 if z>1 else 17.35)
    x,X,y,Y=bounds
    pipe('Contorno de referência',zinc,[(x,y,z),(X,y,z),(X,Y,z),(x,Y,z),(x,y,z)],.013)
for m,k,v in [(azul,'H17',H['rota']),(och,'C17',E['rota17'])]:pipe('Destaque | '+k,m,v,.054)
for pos,lab in [((-6.59,13.62,-.16),'P1  /  B4'),((5.46,-.68,9.78),'TORRE'),((3.97,6.62,2.49),'QDG')]:
    t=tag('Referência',lab,pos,.428,navy);t.rotation_euler=paths.camera.rotation_euler
exec('\n'.join(defs[289:299]),globals())
sc.frame_end=57
fcam(56,'Torre | água e tomada de serviço',(5.51,-2.007,9.028),(5.47,-.77,8.744),21)
fcam(57,'Térreo | quadro geral no corredor',(6.829,6.433,1.577),(4.708,6.09,1.373),25)
lightAt('E17 | preenchimento',(5.53,-1.988,9.32),(5.45,-.756,8.68),24,1.96,I,color=(1,.94,.85))
sc.name='01   •   R17 PRINCIPAL | Social + Suíte 3 | 57 vistas'
sc['Estudo']='Casa de sítio • Bahia • R17'
sc['Elétrica']='QDG, QFV e E17. Ver 24 a 31. C17 exclusivo, C18 para B4. Esquema funcional, sem dimensionamento.'
sc['Água']+=' B4 exclusiva de P1 para H17. Ver folha 24.'
geo=json.loads((root/'Fontes/geometria.json').read_text())


geo.update(cenas={s.name[:2]:s.name.split('•')[-1].strip() for s in bpy.data.scenes},fotos={str(t.frame):t.camera.name.split('•')[-1].strip() for t in sc.timeline_markers})
assert len(geo['passeio'])==34 and len(geo['fotos'])==57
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
        tx.clear();tx.name='LEIA-ME • R17'
        tx.write('CASA DE SÍTIO     /     R17     •     Estudo preliminar em metros\n\n')
        tx.write('Use o seletor de cenas. Na 01, digite o quadro da vista e use o 0 numérico para olhar pela câmera.\nA cena 08 é um passeio para a prévia no Blender. Use a barra de espaço. Não há vídeo exportado.\n')
        tx.write('F10 e F47 | Despensa fechada. F41 | Escada livre. F48 e F49 | Lago e horta. F50 | Ducha aberta. B2H é uma espera tampada.\n')
        tx.write('F53 | Painel. 29 | Corte de B3. 30 | Linhas até a frente norte.\nF51 e F52 | Jardim de chuva e dissipador. Cenas 27 e 28 | Lâmina e percurso. '+sc['Água']+'\n')
        tx.write('Cobertura | S16, S31, S32, F54 e F55. '+sc['Cobertura']+'\n')
        tx.write('F56 e F57 | H17, E17 e quadro. Cenas 33 a 35 | serviço, setores e rotas. '+sc['Elétrica']+'\n')
        tx.write('Closets e despensa em reboco branco. Espelho de corpo inteiro no closet master à direita da entrada do quarto.\n')
        tx.write('Entrada com dois pilares de pedra e duas lanternas. Sem travessa superior.\n'+sc['Banheiros']+'\n'+sc['Esgoto']+'\n')
        tx.write('O acesso técnico, a estrutura e as instalações requerem projetos executivos. Consulte Abrir.html e Projeto.md.\n\n')
        for k,v in sorted(geo['cenas'].items()):tx.write(k+'     '+v+'\n')
        for k,v in sorted(geo['fotos'].items(),key=lambda x:int(x[0])):tx.write('F%02d    '%int(k)+v+'\n')
assert len(bpy.data.scenes)==35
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


if '--previa' in sys.argv:render10([133,134,135,56,57])
if '--ci' in sys.argv or '--fotos' in sys.argv:render10([133,134,135,56,57,116,54,132,115,114,103],True)
