"""R18 • abrir a R17 original pelo Blender em segundo plano. Usa as funções da base R11."""
import bpy,json,sys,random,time,math
from math import *
from mathutils import Vector,Matrix
from pathlib import Path
root=Path(bpy.data.filepath).resolve().parent
src=root/'R11/Fontes'
W=Path(__file__).resolve().parent;out=W.parent/'Recriacao18'
assert bpy.app.background and len(bpy.data.scenes)==35
for sub in ['Fontes','Perspectivas']:(out/sub).mkdir(parents=True,exist_ok=True)
t0=time.time();random.seed(721);U=random.uniform;pick=random.choice
sc=next(s for s in bpy.data.scenes if s.name.startswith('01 '));bpy.context.window.scene=sc
assert 'R17' in sc.name
B,T,M,R,L,I,FX,LL,HS=list(sc.collection.children)[:9]
base=(src/'Base/casa.py').read_text().splitlines();defs=(src/'revisao.py').read_text().splitlines()
for a,b in [(16,40),(43,64)]:exec('\n'.join(defs[a-1:b]),globals())
def group(n):return next(g for g in bpy.data.collections if g.name.startswith(n+' '))
I=group('06');FX=group('07');L=group('05');tour=scene(8)
P=json.loads((W/'R18.json').read_text())
E=P['eletrica'];H=P['agua']['servico']
enam=mt['20  Aço | verde profundo'];zinc=mt['20  Zinco | degraus'];och=mt['20  Marcador | âmbar']
navy,azul,ivory,terra=[mt[k] for k in ['17 | Marinho elétrico','17 | Serviço H17','17 | Isolante marfim','17 | Sinal de corte']]
def tag(n,t,pos,size,m=navy,rot=pi):
    d=bpy.data.curves.new(n,'FONT');d.body=t;d.size=size;d.align_x='CENTER';d.align_y='CENTER';d.extrude=.00045;d.materials.append(m)
    o=obj(n,d,pos);o.rotation_euler=(pi/2,0,rot);return o
def studio17(n,title,groups,p,q,sz,lamps):
    s=variant('%02d   •   '%n+title,groups);s.world=scene(14).world
    s.camera=camera(title,p,q,s.collection,scale=sz)
    for pt,power,size in lamps:lightAt('Estudo | luz difusa',pt,q,power,size,s.collection,color=(1,.965,.904))
    return s
for s in list(bpy.data.scenes):
    if s.name[:2] in ('33','34','35'):bpy.data.scenes.remove(s)
qdold=child(T,'EL 01')
for o in list(qdold.objects):drop(o)
bpy.data.collections.remove(qdold)
tap=child(R,'C 09')
for o in list(tap.objects):
    if o.name.startswith(('E17 |','H17 | separador')):drop(o)
tap.name='C 09   •   H17 | registro pressurizado'
for o in list(I.objects):
    if o.name.startswith('E17 | preenchimento'):drop(o)
pump=child(L,'L 29')
sock=col('C 10   •   Tomada interna | abrir a porta',R)
x,y,z=E['E17']
cb('E17 | placa interna',ivory,x,y+.019,z,.111,.04,.149,.009)
cb('E17 | tampa',enam,x,y+.052,z,.091,.034,.101,.008)
cb('E17 | lingueta',zinc,x,y+.073,z-.036,.044,.011,.012,.002)
tag('E17 | código','C17',(x,y+.041,z+.061),.013,navy,0)
# Vista desde o interior para a face interna da porta
inn=studio17(33,'Torre | lado de dentro da porta',[sock],(6.48,1.24,8.91),(6.46,-.55,8.792),1.78,[((6.015,.2,9.24),24,1.45)])
C=col('33   /   Parede em corte',inn.collection)
cb('Parede sul',micro,5.75,-.675,8.68,1.2,.15,2.2)
cb('Jamba',zinc,6.37,-.67,8.65,.05,.162,2.10,.006)
cb('Folha de serviço',enam,6.865,-.662,8.607,.929,.069,2.008,.009)
for i in range(12):cb('Veneziana',steel,6.865,-.62,9.098+i*.035,.741,.034,.027,.003)
cb('Roseta',zinc,6.468,-.614,8.62,.05,.022,.162,.006)
ln('Trinco',brass,(6.47,-.565,8.62),(6.614,-.565,8.62),.014)
ln('Ligação',brass,(6.47,-.62,8.62),(6.47,-.56,8.62),.015)
# Quadros na face oeste da casa técnica, voltados para dentro
qd=col('EL 03   •   QDG e essenciais | subsolo',B)
for n,w,h in [('QDG',.82,1.08),('QDE',.45,.56)]:
    x,y,z=E[n]
    cb(n+' | chassi',navy,x-.075,y,z,.15,w,h,.018)
    cb(n+' | porta',ivory,x-.161,y,z,.032,w-.018,h-.018,.015)
    cb(n+' | faixa',enam,x-.182,y,z+h*.26,.015,w*.85,.095,.005)
    tag(n+' | título',n+('   /   CASA' if n=='QDG' else '   /   ESSENCIAIS'),(x-.193,y,z+h*.26),.032 if n=='QDG' else .027,ivory,-pi/2)
    cb(n+' | trava',zinc,x-.188,y-w*.38,z,.025,.028,.067,.004)
    tag(n+' | aviso','MÚLTIPLAS FONTES',(x-.182,y,z-h*.275),.022,terra,-pi/2)
lightAt('Técnica | difusor',(2.63,7.84,-.61),(4.4,7.77,-1.5),59,1.83,I)
# Quadro aberto em cena independente, indicativo de agrupamentos
panel=studio17(34,'Quadros abertos | circuitos e proteção',[],(5,-4.3,1.45),(5,0,1.45),2.97,[((5.8,-2.15,2.65),117,2),((4,-1.22,1.19),28,1.44)])
C=col('34   /   Representação funcional',panel.collection)
for n,x,d,cols in [('QDG',5.46,1.72,8),('QDE',4.16,.80,3)]:
    cb(n+' | caixa',navy,x,.03,1.45,d,.12,1.52,.019)
    cb(n+' | fundo',zinc,x,-.039,1.45,d-.058,.035,1.44,.012)
    tag('Título',n+('   /   DISTRIBUIÇÃO' if cols>3 else '   /   ESSENCIAIS'),(x,-.061,2.085),.05,ivory)
    items=[c for c in E['circuitos'] if c['quadro']==n]
    for i in range(5):
        z=1.879-i*.239
        cb('Trilho',dark,x,-.065,z,d-.137,.03,.076,.002)
        if not i:
            tit=['GERAL','DPS','DR*','SOLAR'] if cols==8 else ['ENTRADA','DPS']
            for j,u in enumerate(tit):
                a=x+((len(tit)-1)/2-j)*(d-.115)/len(tit)
                cb('Proteção '+u,och if u=='DPS' else enam,a,-.109,z,(d-.124)/len(tit)-.007,.082,.187,.005)
                tag('Proteção',u,(a,-.155,z),.044,navy if u=='DPS' else ivory)
            continue
        for j,c in enumerate(items[(i-1)*cols:i*cols]):
            a=x+((cols-1)/2-j)*.192
            cb(c['id']+' | '+c['uso'],ivory if not c['reserva'] else och,a,-.11,z,.181,.085,.188,.008)
            if not c['reserva']:cb('Dispositivo',enam if n=='QDE' else navy,a,-.169,z+.028,.074,.043,.046,.004)
            tag('Circuito',c['id'],(a,-.157,z-.048),.041)
    tag('Observação','FUNÇÕES   /   SEM ESCALA DIN' if n=='QDG' else 'REDE   +   BATERIA',(x,-.065,.79),.029,ivory)
# Módulos e inversor para circuitos selecionados
bank=col('EL 04   •   Banco | abrigo técnico externo',L)
bx,by,_=E['banco']['pos']
cb('Base elevada',con,bx,by,.012,.99,2.33,.324,.019)
cb('Fundo técnico',stone,bx-.264,by,1.242,.115,2.075,2.142)
cb('Proteção superior',enam,bx+.073,by,2.344,1.011,2.26,.078,.012)
for l in (-1,1):cb('Retorno do abrigo',con,bx+.018,by+l*.999,1.242,.61,.071,2.142,.006)
for i in range(2):
    z=.456+i*.444
    cb('LFP | módulo '+str(i+1),ivory,bx,by-.428,z,.383,.756,.428,.025)
    cb('Bateria | encaixe',navy,bx+.198,by-.428,z+.08,.025,.22,.049,.006)
    tag('Capacidade','5.12 kWh',(bx+.193,by-.428,z-.054),.038,enam,pi/2)
cb('BMS',enam,bx,by-.428,1.203,.364,.754,.149,.014)
tag('BMS | reserva','BMS    /    LFP',(bx+.19,by-.428,1.2),.033,ivory,pi/2)
cb('Inversor do banco',ivory,bx-.04,by+.442,1.49,.32,.65,.805,.028)
cb('Visor',navy,bx+.133,by+.442,1.59,.033,.392,.144,.01)
tag('ESS','ESS   /   QDE',(bx+.156,by+.442,1.59),.03,ivory,pi/2)
cb('Corte e proteção CC',enam,bx-.075,by+.442,.709,.258,.41,.362,.009)
tag('Corte CC','CC',(bx+.059,by+.442,.715),.045,ivory,pi/2)
pipe('Ligação CC | rota',dark,[(bx,by-.04,1.21),(bx,by+.107,1.21),(bx,by+.107,.677),(bx,by+.44,.677),(bx,by+.44,1.26)],.024)
studio17(40,'Reserva | banco e inversor dedicados',[bank],(20.82,7.11,2.85),(15.84,5.1,1.1),4.19,[((18,4,3),98,2)])
# Condensadora e terminais
air=E['clima'];outdoor=col('AV 01   •   Unidade externa a oeste',L)
x,y,z=air['ue']
cb('Sapata',con,x,y,-.032,.79,1.38,.236,.012)
for t in [-1,1]:cb('Apoio resiliente',dark,x,y+t*.35,.113,.424,.123,.072,.01)
cb('Condensadora multi',ivory,x,y,.707,.46,.92,1.14,.021)
for zz in (.433,.977):
    rod('Ventilador',navy,(x+.224,y-.081,zz),(x+.245,y-.081,zz),.24,k=48)
    for j in range(6):
        a=.044+j*.037
        pipe('Grade',zinc,[(x+.253,y-.081+a*cos(k*pi/20),zz+a*sin(k*pi/20)) for k in range(41)],.004)
    for j in range(8):ln('Raio',zinc,(x+.256,y-.081,zz),(x+.256,y-.081+.225*cos(j*pi/4),zz+.225*sin(j*pi/4)),.005)
tag('UE','UE',(x+.239,y+.304,1.152),.058,navy,pi/2)
inside=[]
for i,room in enumerate(air['salas']):
    x,y,z=room['pos'];h=1.074 if i==4 else .88;u=1 if i==2 else -1
    C=col('AV %02d   •   '%(i+2)+room['nome'],T if i<3 else M);inside.append(C)
    cb('EV %d | '%(i+1)+room['nome'],ivory,x,y,z,h,.245,.31,.038)
    cb('Aleta',navy,x,y+u*.111,z-.087,h-.092,.029,.053,.009)
    cb('Defletor',ivory,x,y+u*.129,z-.092,h-.112,.016,.017,.004)
    cb('Visor',enam,x+.33,y+u*.123,z+.02,.059,.008,.023,.004)

def diagram(n,title,groups,at,aim,width):
    s=studio17(n,title,groups,at,aim,width,[((6,4,14),1600,9)])
    return s
def callout(s,lab,p,size=.28):
    t=tag('Legenda',lab,p,size,navy);t.rotation_euler=s.camera.rotation_euler
def outline(a,b,c,d,z):
    pipe('Projeção',zinc,[(a,c,z),(b,c,z),(b,d,z),(a,d,z),(a,c,z)],.027)
s=diagram(35,'Prumada da torre | serviço e alimentação',[tap,qd,sock,pump],(30,27,18),(0,6.4,3.8),26)
C=col('35   /   Serviço',s.collection)
for z in [-2.95,0,2.95,7.59]:
    if z>7:outline(4.05,7.6,-.75,2.5,z)
    else:outline(0,11.7,0,10.05 if z>1 else 17.35,z)
for m,k,v in [(azul,'H17',H['rota']),(och,'C17',E['rota17'])]:pipe('Destaque | '+k,m,v,.066)
for pos,lab in [((-6.59,13.62,-.16),'P1  /  B4'),((5.46,-.68,9.78),'TORRE'),((3.97,7.72,-.35),'QDG')]:callout(s,lab,pos,.433)
# Rede por andar. Planos independentes para inspeção. Não define o eletroduto real.
for n,l,z,k in [(36,'S',-2.95,'Subsolo'),(37,'T',0,'Térreo'),(38,'M',2.95,'Mezanino')]:
    h=10.05 if l=='M' else 17.35
    s=diagram(n,'Elétrica | '+k,[qd] if l=='S' else [],(4.3,h/2+5,32),(4.3,h/2,z+1.23),23.8 if l=='M' else 35)
    C=col(str(n)+'   /   Instalações internas',s.collection)
    cb('Base',micro,5.85,h/2,z-.052,11.7,h,.094)
    walls=[(0,0,11.7,0),(0,h,11.7,h),(0,0,0,h),(11.7,0,11.7,h),(4.575,0,4.575,10.05),(7.025,0,7.025,5.35 if l=='S' else 7.75)]
    walls+=({'S':[(0,5.525,4.5,5.525),(0,10.2,11.7,10.2),(7,5.275,11.7,5.275)],'T':[(0,5.275,4.5,5.275),(0,1.875,4.5,1.875),(0,10.125,4.5,10.125),(7,4.375,11.7,4.375),(7,7.825,11.7,7.825),(7,10.12,11.7,10.12),(0,6.88,4.5,6.88)],'M':[(0,3.675,4.5,3.675),(0,6.075,4.5,6.075),(7,5.975,11.7,5.975),(7,7.675,11.7,7.675)]})[l]
    for x,y,X,Y in walls:cb('Parede em corte',stone,(x+X)/2,(y+Y)/2,z+.26,abs(x-X)+.1,abs(y-Y)+.1,.52,.005)
    if l=='T':outline(-3.85,0,-.95,10.2,z)
    for i,c in enumerate(E['circuitos']):
        if c['nivel']!=l or c['reserva']:continue
        a=z+2.43-(i%5)*.092;start=[4.5,7.48,a] if c['quadro']=='QDG' else [4.5,8.28,a]
        m=och if c['tipo']=='L' else azul if c['tipo']=='T' else terra
        if c['quadro']=='QDE':m=enam
        for x,y in c['pontos']:
            b=a if c['tipo']=='L' else z+1.018
            path=[start,(x,start[1],a),(x,y,a)]
            if a!=b:path.append((x,y,b))
            pipe(c['id']+' | diretriz',m,path,.024)
            cyl('Ponto '+c['id'],m,x,y,b,.06,.149)
            callout(s,c['id'][1:],(x,y,b+.128),.16)
            start=[x,y,a]
    pipe('Prumada geral',navy,[(4.48,7.48,z+.1),(4.48,7.48,z+2.62)],.075)
    callout(s,'QDG' if l=='S' else 'PRUMADA',(5.46,7.26,z+2.59),.28)
s=diagram(39,'Climatização | cinco ambientes',[outdoor]+inside,(25,23,18),(6.71,4.94,2.46),23)
C=col('39   /   Linhas de fluido | estudo',s.collection)
for z in [0,2.95]:outline(0,11.7,0,10.05,z)
for i,room in enumerate(air['salas']):
    x,y,z=room['pos']
    pipe('EV %d | trajetório conceitual'%(i+1),[azul,enam,terra,och,navy][i],room['rota'],.058)
    callout(s,'EV %d'%(i+1),(x,y,z+.49),.339)
callout(s,'UE',(13.65,2.2,1.74),.399)
exec('\n'.join(defs[289:299]),globals())
fcam(56,'Patamar | somente água na fachada',(5.66,-2.145,9.01),(5.67,-.77,8.71),19)
fcam(57,'Subsolo | quadros na casa técnica',(2.124,7.34,-1.338),(4.42,7.80,-1.425),32)
sc.name='01   •   R18 PRINCIPAL | Casa e instalações | 57 vistas'
sc['Estudo']='Casa de sítio • Bahia • R18'
sc['Elétrica']='QDG e QDE na casa técnica. C17 e tomada interna da torre. Banco dedicado e climatização. S36 a S40. Pré-dimensionamento.'
geo=json.loads((root/'Fontes/geometria.json').read_text())


geo.update(cenas={s.name[:2]:s.name.split('•')[-1].strip() for s in bpy.data.scenes},fotos={str(t.frame):t.camera.name.split('•')[-1].strip() for t in sc.timeline_markers})
assert len(geo['passeio'])==34 and len(geo['fotos'])==57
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
        tx.clear();tx.name='LEIA-ME • R18'
        tx.write('CASA DE SÍTIO     /     R18     •     Estudo preliminar em metros\n\n')
        tx.write('Use o seletor de cenas. Na 01, digite o quadro da vista e use o 0 numérico para olhar pela câmera.\nA cena 08 é um passeio para a prévia no Blender. Use a barra de espaço. Não há vídeo exportado.\n')
        tx.write('F10 e F47 | Despensa fechada. F41 | Escada livre. F48 e F49 | Lago e horta. F50 | Ducha aberta. B2H é uma espera tampada.\n')
        tx.write('F53 | Painel. 29 | Corte de B3. 30 | Linhas até a frente norte.\nF51 e F52 | Jardim de chuva e dissipador. Cenas 27 e 28 | Lâmina e percurso. '+sc['Água']+'\n')
        tx.write('Cobertura | S16, S31, S32, F54 e F55. '+sc['Cobertura']+'\n')
        tx.write('F56 e F57 | Patamar e casa técnica. Cenas 33 a 35 | serviço, setores e rotas. '+sc['Elétrica']+'\n')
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


if '--ci' in sys.argv or '--fotos' in sys.argv:render10([133,134,135,136,137,138,139,140,57,56,116,54,132,102,103,104,39,14,15,12],True)
