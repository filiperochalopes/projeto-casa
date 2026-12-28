"""R21 • abrir a R20 original pelo Blender em segundo plano. Usa as funções da base R11."""
import bpy,json,sys,random,time,math
from math import *
from mathutils import Vector,Matrix
from pathlib import Path
root=Path(bpy.data.filepath).resolve().parent
src=root/'R11/Fontes'
W=Path(__file__).resolve().parent;out=W.parent/'Recriacao21'
assert bpy.app.background and len(bpy.data.scenes)==40
for sub in ['Fontes','Perspectivas']:(out/sub).mkdir(parents=True,exist_ok=True)
t0=time.time();random.seed(721);U=random.uniform;pick=random.choice
sc=next(s for s in bpy.data.scenes if s.name.startswith('01 '));bpy.context.window.scene=sc
assert 'R20' in sc.name
B,T,M,R,L,I,FX,LL,HS=list(sc.collection.children)[:9]
base=(src/'Base/casa.py').read_text().splitlines();defs=(src/'revisao.py').read_text().splitlines()
for a,b in [(16,40),(43,64)]:exec('\n'.join(defs[a-1:b]),globals())
def group(n):return next(g for g in bpy.data.collections if g.name.startswith(n+' '))
I=group('06');FX=group('07');L=group('05');tour=scene(8)
P=json.loads((W/'R21.json').read_text())
A=P['agua'];E=A['excesso'];J=E['JC1'];E1=E['E1'];S1=E['S1']
# Revisão com as mesmas referências de cena, sem abrir uma janela ou renderizar animação.
exec('\n'.join(defs[289:299]),globals())
M=group('03'); B=group('01')
q=E['contingencia']['B3']
navy=mt['17 | Marinho elétrico']
ivory=material('21 | Marfim acetinado','e1dcd2',.52)
green=material('21 | Esmalte pinheiro','264540',.41,.42)
matte=material('21 | Antracite fosco','1c2023',.44,.31)
fu=material('21 | Tecido opaco','202428',.94,0,('34383a',47,.0006,121))
alu=material('21 | Alumínio natural','968b78',.34,.73)
end=material('21 | Borracha de vedação','151614',.77)
jade=material('21 | Piloto de operação','317b65',.21)
alert=material('21 | Alarme em repouso','882c1a',.21)
def txt(n,s,x,y,z,sz,m=ivory):
    t=bpy.data.curves.new(n,'FONT');t.body=s;t.size=sz
    t.align_x='CENTER';t.align_y='CENTER';t.extrude=.00009;t.materials.append(m)
    o=obj(n,t,(x,y,z));o.rotation_euler=(pi/2,0,-pi/2)
    return o

for o in list(sc.objects):
    if o.name.startswith(('M3 |','Q3 | controle','B1 | recalque lateral','H17 | alimentação B4','B2L | percurso','B2T | percurso','B2P | reserva de traçado')) or o.name in ('Bateria','Inversor','Inversor | painel','Bateria | painel','QDG','QDG | painel'):drop(o)
board=group('L 28')
board.name='L 28   •   B3 | retorno e alimentação'
C=group('EL 03')
x,y,z=q['comando']
cb('M3 | junta estanque',end,x-.005,y,z,.011,.101,.151,.003)
cb('M3 | espelho em Q3',matte,x-.015,y,z,.018,.095,.145,.005)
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

D=P['central']
# Parede seca. Interface única D1, sem contato direto com os circuitos de força.
nav=material('21 | Grafite','26393b',.36,.24)
mint=material('21 | Leitura','afdfc7',.35)
blue=material('21 | Potável','286181',.34,.24)
teal=material('21 | Reúso','407459',.35,.3)
terr=material('21 | Ferro esmaltado','943f23',.3,.34)
x,y,z=D['D1']
cb('D1 | armário',nav,x-.073,y,z,.146,.726,.958,.013)
cb('D1 | face',ivory,x-.15,y,z,.021,.712,.933,.012)
cb('D1 | vidro',nav,x-.166,y,z+.198,.02,.608,.341,.009)
txt('D1 | etiqueta','RESERVA     /     QDE',x-.18,y,z+.306,.039)
txt('D1 | cenário','80 %',x-.18,y-.154,z+.169,.085,mint)
for k in range(10):cb('D1 | carga ilustrativa',mint if k<8 else steel,x-.18,y+.005+k*.026,z+.17,.006,.02,.081,.002)
txt('D1 | legenda','BATERIA     /     MODO AUTOMÁTICO',x-.181,y,z+.079,.02)
txt('D1 | título','CONTROLE     /     ÁGUA',x-.165,y,z-.047,.031,navy)
for i,t in enumerate(['B1','B4','B2','RG0']):
    yy=y+(i-1.5)*.155
    rod('D1 | aro',nav,(4.338,yy,z-.212),(4.31,yy,z-.212),.044,k=36)
    cb('D1 | seletor',green,4.3,yy,z-.212,.03,.02,.064,.004)
    cb('D1 | índice',ivory,4.284,yy,z-.197,.003,.006,.021)
    txt('D1 | função',t,4.337,yy,z-.135,.03,nav)
    txt('D1 | nome',['CAIXA','TORRE','CHUVA','CASA'][i],4.337,yy,z-.294,.019,nav)
txt('D1 | base','AUTO     /     BLOQUEIO',4.337,y,z-.389,.021,nav)
pipe('D1 | reserva e quadro',navy,[(4.44,6.84,z),(4.44,7.08,z)],.013)
pipe('D1 | sinal para o inversor',green,[(4.435,y,z+.47),(4.435,y,-.56),(4.435,5.1,-.56),(15.8,5.1,-.56),(15.8,5.54,-.56),(15.8,5.54,1.48)],.007)
# Registros sob visor de inspeção na parede oposta. A distribuição predial por gravidade possui corte próprio na torre.
C=col('S 21   •   Casa técnica | registros e contenção',B)
cb('Revestimento estanque',stone,.02,7.41,-1.579,.039,2.98,2.51,.008)
for v in [6.0,6.985,8.86]:
    cb('Anteparo',inox,.326,v,-1.574,.61,.037,2.5,.006)
cb('Bandeja de contenção',inox,.33,7.43,-2.783,.659,2.894,.073,.009)
cb('Borda de retenção',steel,.643,7.43,-2.698,.037,2.902,.14,.008)
cb('Detector | aviso de água',terr,.556,7.326,-2.719,.11,.141,.045,.006)
cb('Grelha | prever descarga segura',nav,.394,8.224,-2.744,.124,.186,.008,.003)
for i in range(6):cb('Grelha',inox,.394,8.152+i*.029,-2.737,.123,.008,.007,.001)
def wetname(s,y,z,m=ivory,size=.042):
    o=txt('Registro | legenda',s,.448,y,z,size,m)
    o.rotation_euler.z=pi/2
for lab,n,s,yy in D['registros']:
    m=teal if n=='B2' else blue
    cb('Placa | '+lab,m,.426,yy-.109,-.989,.03,.572,.248,.007)
    wetname(lab+'    /    '+n,yy-.11,-.949,ivory,.06)
    wetname(s+'    ·    '+('NÃO POTÁVEL' if n=='B2' else 'POTÁVEL'),yy-.11,-1.051,ivory,.029)
    for yy2 in (yy,yy-.225):
        for zz in (-1.223,-2.142):
            cb('Suporte',steel,.13,yy2,zz,.193,.043,.044,.004)
            cyl('Abraçadeira',inox,.236,yy2,zz,.026,.049,k=36)
    for a,h,r in [(-1.978,.036,.062),(-1.877,.036,.059),(-1.781,.208,.071),(-1.593,.056,.082),(-1.517,.064,.051)]:
        cyl(lab+' | bronze',brass,.236,yy,a,h,r,k=12)
    for zz in [-1.964,-1.86,-1.49]:cyl('Anel',nav,.236,yy,zz,.009,.063,k=32)
    rod(lab+' | castelo',brass,(.23,yy,-1.68),(.354,yy,-1.68),.057,.036,32)
    rod(lab+' | haste',inox,(.34,yy,-1.68),(.5,yy,-1.68),.016,k=24)
    wheel=terr if n=='B2' else navy
    pipe(lab+' | volante',wheel,[(.48,yy+.133*cos(j*pi/36),-1.68+.133*sin(j*pi/36)) for j in range(73)],.016)
    for j in range(5):rod(lab+' | raio',wheel,(.479,yy,-1.68),(.479,yy+.13*cos(j*2*pi/5),-1.68+.13*sin(j*2*pi/5)),.011)
    rod(lab+' | trava',brass,(.473,yy,-1.68),(.514,yy,-1.68),.028,k=6)
    rod(lab+' | fixação',steel,(.11,yy,-.988),(.42,yy,-.988),.015)
    pipe(lab+' | controle de posição',dark,[(.365,yy,-1.684),(.365,yy+.105,-1.684),(.082,yy+.105,-1.684),(.082,yy+.105,-.604)],.006)
C=group('L 16')
for k,pts in D['percursos'].items():pipe(k+' | via casa técnica',teal if k=='B2' else blue,pts,.03 if k!='B4' else .025)
for k in ('B2L','B2T'):
    pts=A['ramais'][k]
    xx,yy=pts[-1]
    pipe(k+' | após RG2',teal,[(xx,yy,-.83) for xx,yy in pts]+[(xx,yy,.33),(xx+(.324 if k=='B2T' else 0),yy-(.426 if k=='B2L' else 0),.33)],.033)
pipe('B2P | saída após RG2',teal,[(-1.87,13,-.83)]+[(a,b,-.542) for a,b in P['pomar']['irrigacao']],.019)
C=group('04')
x,y,z=D['RG0']
pipe('RG0 | saída fria para a casa',blue,[(5.82,.87,8.26),(5.82,.356,z),(4.575,.356,z)],.026)
rod('RG0 | corpo',brass,(x-.091,y,z),(x+.091,y,z),.045,k=24)
cb('RG0 | atuador com comando manual',nav,x,y,z+.085,.168,.095,.098,.006)
cb('RG0 | comando local',terr,x,y,z+.148,.082,.023,.026,.003)
for o in list(scene(35).objects):
    if o.name.startswith('Destaque | H17'):drop(o)
C=scene(35).collection
pipe('Destaque | H17',blue,A['servico']['rota'],.055)
lightAt('Central | registros',(2.68,7.7,-.96),(.225,7.44,-1.64),98,2.12,I,color=(1,.939,.846))
lightAt('Central | quadros',(2.025,6.44,-1.48),(4.46,7.93,-1.42),43,1.75,I,color=(1,.98,.93))
sc.frame_end=61
fcam(53,'M3 | chave de pulso na tampa de Q3',(3.665,8.806,-1.416),(4.338,8.944,-1.445),40)
fcam(57,'Sala de controle | D1, QDG, QDE e Q3',(1.30,7.526,-1.364),(4.425,7.635,-1.436),31)
fcam(61,'Registros | caixa, pressão e chuva',(3.27,7.84,-1.561),(.272,7.433,-1.549),25)
sc['Elétrica']='D1 na casa técnica para operar a reserva e as bombas. M3 na porta de Q3. Banco elevado no abrigo externo, com proteção local.'
sc['Registros']='RG1, RG4 e RG2 mecânicos na parede oposta. RG0 na torre com comando em D1. Prever drenagem e desligamento seguro.'
sc['Obra']='Planejamento em oito pacotes e três marcos de decisão. Ver Abrir.html e folhas 37 e 38.'
assert len([o for o in sc.objects if o.name in ('RG1 | volante','RG2 | volante','RG4 | volante')])==3

# Desviar a antiga rede aparente para o lado da oficina, fora da projeção dos quadros.
C=group('S 03')
velhos=[o for o in list(C.objects) if o.name.startswith('Tubulação aparente') or o.name.split('.')[0]=='Ramal']
print('Rede no teto',[(o.name,list(o.location)) for o in velhos],flush=True)
for o in velhos:drop(o)
for i,m in enumerate((red,cold,con)):
    x=3.6+i*.18;u=5.6-i*.18;y=5.73-i*.123;h=-.625-.118*i;yy=9.22+i*.17
    pipe('S21 | desvio do teto '+str(i+1),m,[(x,.27,-.625),(x,5.28,-.625),(x,y,h),(u,y,h),(u,10.71,h)],.032 if i<2 else .053)
    pipe('S21 | distribuição na oficina '+str(i+1),m,[(u,yy,h),(11.22,yy,h)],.032 if i<2 else .053)

sc.name='01   •   R21 PRINCIPAL | Casa de sítio | 61 vistas'
sc['Estudo']='Casa de sítio • Bahia • R21'
sc['Água']='Jardim após o pomar. B3 com comando M3 no próprio Q3, no subsolo. G e R sem ligação pública.'
sc['Cinema']='Vão oeste com rolô fechado. Oculte M 21 para recolher a tela. Porta vedada. Desempenho a verificar.'
assert not any(o.name.startswith('BC1 |') for o in sc.objects)
assert len([o for o in sc.objects if o.name.startswith('P01 | tela')])==1
geo=json.loads((root/'Fontes/geometria.json').read_text())

geo.update(cenas={s.name[:2]:s.name.split('•')[-1].strip() for s in bpy.data.scenes},fotos={str(t.frame):t.camera.name.split('•')[-1].strip() for t in sc.timeline_markers})
assert 'M3' in geo['fotos']['53'] and 'Suíte 2' in geo['fotos']['45']
assert 'master' in geo['fotos']['17']
assert len(geo['passeio'])==34 and len(geo['fotos'])==61
(out/'Fontes/geometria.json').write_text(json.dumps(geo,ensure_ascii=False,indent=2))
for s in bpy.data.scenes:s.use_fake_user=True
bpy.context.window.scene=sc;sc.frame_set(57);sc.camera=cams[57]
for screen in bpy.data.screens:
    for ar in screen.areas:
        if ar.type=='VIEW_3D':
            sp=ar.spaces.active;sp.use_local_camera=False;sp.camera=sc.camera;sp.clip_end=700
            sp.overlay.show_overlays=False;sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
            sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=6
bpy.context.view_layer.update()
for tx in bpy.data.texts:
    if 'LEIA-ME' in tx.name:
        tx.clear();tx.name='LEIA-ME • R21'
        tx.write('CASA DE SÍTIO     /     R21     •     Estudo preliminar em metros\n\n')
        tx.write('Use o seletor de cenas. Na 01, digite o quadro da vista e use o 0 numérico para olhar pela câmera.\nA cena 08 é um passeio para a prévia no Blender. Use a barra de espaço. Não há vídeo exportado.\n')
        tx.write('F10 e F47 | Despensa fechada. F41 | Escada livre. F48 e F49 | Lago e horta. F50 | Ducha aberta. B2H é uma espera tampada.\n')
        tx.write('F60 | Suíte 1. F20 e F58 | Escritório com três telas. F14, F23 e F59 | Cinema e blackout. Ocultar M 21 para recolher a tela.\nF53 | M3 em Q3. F57 | Central do subsolo. F61 | Registros gerais. 29 | Corte de B3. 30 | Linhas até a frente norte.\nF51 e F52 | Jardim de chuva e dissipador. Cenas 27 e 28 | Lâmina e percurso. '+sc['Água']+'\n')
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


if '--ci' in sys.argv or '--fotos' in sys.argv:render10([57,19,102] if "--ajuste" in sys.argv else [57,53,61,19,102,135,136,107],True)
