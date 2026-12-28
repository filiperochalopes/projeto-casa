"""R20 • abrir a R19 original pelo Blender em segundo plano. Usa as funções da base R11."""
import bpy,json,sys,random,time,math
from math import *
from mathutils import Vector,Matrix
from pathlib import Path
root=Path(bpy.data.filepath).resolve().parent
src=root/'R11/Fontes'
W=Path(__file__).resolve().parent;out=W.parent/'Recriacao20'
assert bpy.app.background and len(bpy.data.scenes)==40
for sub in ['Fontes','Perspectivas']:(out/sub).mkdir(parents=True,exist_ok=True)
t0=time.time();random.seed(721);U=random.uniform;pick=random.choice
sc=next(s for s in bpy.data.scenes if s.name.startswith('01 '));bpy.context.window.scene=sc
assert 'R19' in sc.name
B,T,M,R,L,I,FX,LL,HS=list(sc.collection.children)[:9]
base=(src/'Base/casa.py').read_text().splitlines();defs=(src/'revisao.py').read_text().splitlines()
for a,b in [(16,40),(43,64)]:exec('\n'.join(defs[a-1:b]),globals())
def group(n):return next(g for g in bpy.data.collections if g.name.startswith(n+' '))
I=group('06');FX=group('07');L=group('05');tour=scene(8)
P=json.loads((W/'R20.json').read_text())
A=P['agua'];E=A['excesso'];J=E['JC1'];E1=E['E1'];S1=E['S1']
# Revisão com as mesmas referências de cena, sem abrir uma janela ou renderizar animação.
exec('\n'.join(defs[289:299]),globals())
M=group('03'); B=group('01')
q=E['contingencia']['B3']
for o in list(sc.objects):
    if o.name.startswith('BC1 |'):drop(o)
board=group('L 28')
for o in list(board.objects):drop(o)
board.name='L 28   •   M3 | chamada local e linhas de B3'
navy=mt['17 | Marinho elétrico']
ivory=material('20 | Marfim acetinado','e1dcd2',.52)
green=material('20 | Esmalte pinheiro','264540',.41,.42)
matte=material('20 | Antracite fosco','1c2023',.44,.31)
fu=material('20 | Tecido opaco','202428',.94,0,('34383a',47,.0006,121))
alu=material('20 | Alumínio natural','968b78',.34,.73)
end=material('20 | Borracha de vedação','151614',.77)
jade=material('20 | Piloto de operação','317b65',.21)
alert=material('20 | Alarme em repouso','882c1a',.21)
def txt(n,s,x,y,z,sz,m=ivory):
    t=bpy.data.curves.new(n,'FONT');t.body=s;t.size=sz
    t.align_x='CENTER';t.align_y='CENTER';t.extrude=.00009;t.materials.append(m)
    o=obj(n,t,(x,y,z));o.rotation_euler=(pi/2,0,-pi/2)
    return o
# A fachada traz só o posto de comando. A alimentação da bomba segue independente.
C=board
x,y,z=q['comando']
cb('M3 | junta estanque',end,x-.005,y,z,.011,.101,.151,.003)
cb('M3 | espelho sob a varanda',matte,x-.015,y,z,.018,.095,.145,.005)
for v in [-1,1]:
    for h in [-1,1]:rod('M3 | fixação',alu,(x-.023,y+.038*h,z+v*.063),(x-.025,y+.038*h,z+v*.063),.0021,k=20)
txt('M3 | identificação','B3    /    CHUVA',x-.0245,y,z+.054,.0083)
for k,m,s in [(-1,jade,'BOMBA'),(1,alert,'ALERTA')]:
    t=y+.021*k
    rod('M3 | aro',alu,(x-.023,t,z+.037),(x-.027,t,z+.037),.0068,k=32)
    rod('M3 | piloto',m,(x-.027,t,z+.037),(x-.029,t,z+.037),.005,k=32)
    txt('M3 | função',s,x-.0245,t,z+.024,.0056)
rod('M3 | aro',alu,(x-.022,y,z-.012),(x-.03,y,z-.012),.022,k=64)
rod('M3 | base',end,(x-.03,y,z-.012),(x-.038,y,z-.012),.0185,k=48)
cb('M3 | seletor com mola',green,x-.046,y,z-.012,.02,.012,.04,.003)
cb('M3 | índice',ivory,x-.056,y,z-.001,.001,.003,.012,.00045)
txt('M3 | repouso','AUTO',x-.0245,y,z+.014,.0055)
txt('M3 | solicitação','PEDIR',x-.0245,y+.034,z-.011,.0055)
txt('M3 | retorno','UM CICLO',x-.0245,y,z-.05,.0069)
# Posições e percurso para coordenação. Não constituem dimensionamento elétrico.
xx,yy=q['quadro'];zz=-1.42
pipe('M3 | somente sinal',green,[(x,y,z),(.4,y,z),(.4,y,-.82),(.4,yy,-.82),(xx-.13,yy,-.82),(xx-.13,yy,zz+.18)],.008)
u=q['rota']
pipe('C21 | Q3 a B3',navy,[(xx-.12,yy,zz+.195),(xx-.12,yy,-.41)]+[(a,b,-.41) for a,b in u[1:]]+[(-13.45,57.97,-.41),(-13.45,57.97,-1.69)],.017)
pipe('B3 | retorno de nível',green,[(xx-.095,yy+.08,zz+.195),(xx-.095,yy+.08,-.455)]+[(a,b+.08,-.455) for a,b in u[1:]]+[(-13.63,57.66,-.455)],.009)
C=group('EL 03')
cb('Q3 | gabinete B3',navy,xx-.07,yy,zz,.14,.33,.433,.009)
cb('Q3 | tampa',ivory,xx-.148,yy,zz,.023,.322,.42,.008)
cb('Q3 | placa',green,xx-.162,yy,zz+.105,.012,.28,.07,.003)
txt('Q3 | nome','Q3   /   BOMBA',xx-.169,yy,zz+.105,.022)
txt('Q3 | controle','NÍVEL    +    PROTEÇÃO',xx-.161,yy,zz-.08,.015,navy)
cb('Q3 | trinco',steel,xx-.169,yy-.122,zz,.021,.017,.046,.003)
pipe('C21 | QDE ao Q3',navy,[(xx-.075,8.505,zz),(xx-.075,yy-.165,zz)],.013)
fcam(53,'M3 | chave de pulso na varanda',(-.796,10.531,1.475),(-.166,10.733,1.436),50)
fcam(57,'Subsolo | QDG, essenciais e comando Q3',(1.822,7.513,-1.33),(4.39,8.101,-1.428),32)


# Sala de vídeo. Vão da fachada oeste de 80 x 87 cm e comando manual sem corrente.
C=col('M 20   •   Cinema | vedação e acústica',M)
a,b,c,d=P['cinema']['vao_oeste']
for v in (a-.022,b+.022):
    cb('P01 | canal',matte,11.674,v,4.877,.052,.046,.975,.004)
    cb('P01 | lábio',end,11.655,v,4.877,.009,.026,.955,.002)
    cb('J01 | vedação vertical',end,11.727,v+(.026 if v<a else -.026),4.885,.012,.014,.879,.002)
for hz in (c,d):cb('J01 | vedação',end,11.726,1.4,hz,.015,.805,.013,.002)
cb('P01 | caixa do rolo',matte,11.65,1.4,5.409,.116,.927,.11,.009)
cb('P01 | perfil de arremate',alu,11.591,1.4,5.371,.005,.884,.004,.001)
cb('P01 | batente inferior',end,11.671,1.4,4.401,.053,.893,.022,.003)
black=col('M 21   •   Blackout | ocultar para recolher',M)
cb('P01 | tela opaca',fu,11.673,1.4,4.903,.009,.836,.978,.001)
cb('P01 | barra inferior',matte,11.661,1.4,4.424,.042,.845,.036,.004)
cb('P01 | puxador sem cordão',alu,11.625,1.4,4.418,.044,.131,.016,.004)
# Marco, borracha contínua e vedação automática no encontro com o piso
C=group('M 20')
for y in [4.637,5.413]:cb('P02 | vedação lateral',end,7.052,y,4.008,.014,.012,2.112,.0018)
cb('P02 | vedação superior',end,7.052,5.025,5.06,.014,.781,.014,.002)
cb('P02 | guilhotina embutida',alu,7.048,5.025,2.981,.015,.76,.033,.002)
cb('P02 | lábio no piso',end,7.043,5.025,2.958,.022,.762,.016,.002)
for o in sc.objects:
    if o.name.startswith('Vídeo • acesso | folha') and abs(-o.location.y-5.025)<.12:
        o.name='P02 | porta maciça do cinema'
        o['Requisito']='Conjunto ensaiado com batente, vedações e guilhotina automática. Verificar em campo.'
    if o.type=='LIGHT':
        if o.name.startswith('Vídeo | geral'):o.data.energy=28
        if o.name.startswith('Vídeo | aparador'):o.data.energy=12
        if o.name.startswith('Vídeo | rebote da tela'):o.data.energy=56
        if o.name.startswith('Vídeo | banho de luz'):o.data.energy=5.5
for x in (7.38,11.42):
    cb('Cinema | base antivibratória',end,x,.26,2.957,.279,.342,.014,.003)
for i in (8.075,9.4,10.725):
    cb('Cinema | painel traseiro',matte,i,5.869,4.177,1.177,.06,1.19,.013)
    cb('Cinema | tecido acústico',fu,i,5.831,4.177,1.15,.023,1.16,.01)
fcam(59,'Cinema | persiana e guias laterais',(10.055,2.28,4.676),(11.662,1.385,4.877),32)
sc.name='01   •   R20 PRINCIPAL | Casa de sítio | 60 vistas'
sc['Estudo']='Casa de sítio • Bahia • R20'
sc['Água']='Jardim após o pomar. B3 com comando Q3 no subsolo e M3 na varanda. G e R sem ligação pública.'
sc['Cinema']='Vão oeste com rolô fechado. Oculte M 21 para recolher a tela. Porta vedada. Desempenho a verificar.'
assert not any(o.name.startswith('BC1 |') for o in sc.objects)
assert len([o for o in sc.objects if o.name.startswith('P01 | tela')])==1
geo=json.loads((root/'Fontes/geometria.json').read_text())

geo.update(cenas={s.name[:2]:s.name.split('•')[-1].strip() for s in bpy.data.scenes},fotos={str(t.frame):t.camera.name.split('•')[-1].strip() for t in sc.timeline_markers})
assert 'M3' in geo['fotos']['53'] and 'Suíte 2' in geo['fotos']['45']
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
        tx.clear();tx.name='LEIA-ME • R20'
        tx.write('CASA DE SÍTIO     /     R20     •     Estudo preliminar em metros\n\n')
        tx.write('Use o seletor de cenas. Na 01, digite o quadro da vista e use o 0 numérico para olhar pela câmera.\nA cena 08 é um passeio para a prévia no Blender. Use a barra de espaço. Não há vídeo exportado.\n')
        tx.write('F10 e F47 | Despensa fechada. F41 | Escada livre. F48 e F49 | Lago e horta. F50 | Ducha aberta. B2H é uma espera tampada.\n')
        tx.write('F60 | Suíte 1. F20 e F58 | Escritório com três telas. F14, F23 e F59 | Cinema e blackout. Ocultar M 21 para recolher a tela.\nF53 | M3 na fachada. F57 | Q3 no subsolo. 29 | Corte de B3. 30 | Linhas até a frente norte.\nF51 e F52 | Jardim de chuva e dissipador. Cenas 27 e 28 | Lâmina e percurso. '+sc['Água']+'\n')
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


if '--ci' in sys.argv or '--fotos' in sys.argv:render10([14,59,23,53,57,51,127,107,102],True)
