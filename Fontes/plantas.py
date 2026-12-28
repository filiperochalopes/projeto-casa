"""R22. Gera DXF ASCII R12 em mm, SVG e caderno A3 a partir da mesma geometria."""
import math,json,html,unicodedata
from pathlib import Path
from math import pi,sin,cos
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
D=Path(__file__).resolve().parent
root=D.parent
G=json.loads((D/'geometria.json').read_text())
P=json.loads((D/'R22.json').read_text())
A=P['agua']
# camada, cor (SVG e PDF), espessura no papel, cor ACI
style={
'base':('A-PISOS','bdb7a7',.15,9),'w':('A-PAREDES','273433',.28,7),'v':('A-VIDROS','277b87',.30,4),'d':('A-PORTAS','a66039',.23,30),
'm':('A-MOBILIARIO','877966',.18,8),'l':('A-LOUCAS','377a79',.22,5),'t':('A-AMBIENTES','1c3936',.18,7),'a':('A-NOTAS','7a4d37',.19,32),
'c':('A-COTAS','79533e',.16,32),'n':('A-EIXOS','8a9a91',.16,9),'p':('L-VEGETACAO','729071',.16,94),'z':('L-PERCURSOS','9d8d6c',.19,34),
'fv':('E-SOLAR','39596b',.19,5),'r':('A-COBERTURA','415356',.26,7),'b':('H-POTAVEL','286aa5',.53,5),'g':('H-PLUVIAL','007662',.49,3),'h':('H-CAPTACAO','ad682d',.42,32)}
style.update({'ex':('M-EXAUSTAO','65528c',.31,6),'hn':('H-ESGOTO','ab4724',.54,30),'hg':('H-CINZAS','00777a',.46,4),'hv':('H-VENT','80598e',.32,6),'hs':('H-ESPERA','c48326',.36,2)})
style.update({'ov':('H-EXTRAVASOR','057e81',.50,4),'so':('H-EMERGENCIA','b8592e',.46,30),'jc':('L-JARDIM-CHUVA','557838',.34,3)})
style.update({'rm':('H-RECALQUE-B3','68419a',.52,190),'qa':('E-ALARME','bc5036',.32,10)})
style.update({'pt':('A-PASSARELA','127363',.31,3),'po':('A-PORTAO','ba581d',.44,30)})
EL=json.loads((D/'Cargas22.json').read_text());HS=A['servico'];circs=EL['circuitos']
elstyle={'el':('E-LUZ','aa580c',.32,30),'et':('E-TOMADAS','175885',.32,5),'eu':('E-ESPECIFICOS','84489c',.34,6),'es':('E-COMANDO','496551',.31,3),'eq':('E-QUADROS','162e3b',.43,7),'ef':('E-FORCA','9e4b2a',.40,30),'eg':('E-PE-BEP','077356',.37,3),'ed':('E-DPS','b04128',.44,1),'eb':('E-RESERVA','84613e',.31,32),'hb':('H-B4-TORRE','166589',.44,5)}
style.update(elstyle)
white='fffefa';warm='f4f0e8'; wet='e4f0ed';garden='eef3e7';wood='e8dccb';water='cae6e9'
def fmt(n):return ('%.2f'%n).replace('.',',')
def safe(s):return unicodedata.normalize('NFKD',str(s).replace('×','x').replace('Ø','D').replace('→','>').replace('−','-').replace('•','-').replace('°',' graus')).encode('ascii','ignore').decode()
def lim(n):return str(round(n,4))
book=canvas.Canvas(str(root/'Plantas.pdf'),pagesize=(420*mm,297*mm))
book.setTitle('Casa de sítio  /  Caderno de plantas  R22');book.setAuthor('Casa de sítio • Estudos de arquitetura')
def ink(c):return HexColor('#'+c)
def txt(x,y,msg,size=9,c='253b38',font='Helvetica',align='left'):
    book.setFont(font,size);book.setFillColor(ink(c))
    getattr(book,{'left':'drawString','right':'drawRightString','center':'drawCentredString'}[align])(x*mm,(297-y)*mm,msg)
def rule(x,y,X,Y,c='b5beb2',w=.22):
    book.setStrokeColor(ink(c));book.setLineWidth(w*mm);book.line(x*mm,(297-y)*mm,X*mm,(297-Y)*mm)
def panel(x,y,w,h,c):
    book.setFillColor(ink(c));book.rect(x*mm,(297-y-h)*mm,w*mm,h*mm,fill=1,stroke=0)
index=[]
class Sheet:
 def __init__(s,code,title,sub,scale,centre):
    s.code=code;s.name=title;s.sub=sub;s.scale=scale;s.k=1000/scale;s.centre=centre
    s.vec=[];s.dx=[];s.u=scale/100;s.width=283/s.k;s.height=229/s.k
    s.vb=(centre[0]-s.width/2,centre[1]-s.height/2,s.width,s.height)
    s.bg='fffefa'
 def path(s,ps,k='m',closed=False,fill=None,dash=False,include=True):
    pts=[(round(x,5),round(y,5)) for x,y in ps]
    s.vec.append((k,'path',pts,closed,fill,dash))
    if not include or len(pts)<2:return
    if len(pts)==2:
        (x,y),(X,Y)=pts
        if (x,y)!=(X,Y):s.ent('LINE',k,10,x*1000,20,-y*1000,30,0,11,X*1000,21,-Y*1000,31,0)
    else:
        s.ent('POLYLINE',k,66,1,10,0,20,0,30,0,70,int(closed))
        for x,y in pts:s.ent('VERTEX',k,10,1000*x,20,-1000*y,30,0,70,0)
        s.ent('SEQEND',k)
 def box(s,x,X,y,Y,k='m',fill=None,dash=False,include=True):
    s.path([(x,y),(X,y),(X,Y),(x,Y)],k,True,fill,dash,include)
 def line(s,x,y,X,Y,k='m',dash=False):s.path([(x,y),(X,Y)],k,dash=dash)
 def circ(s,x,y,r,k='m',fill=None,dash=False):
    s.vec.append((k,'circle',(x,y,r),True,fill,dash));s.ent('CIRCLE',k,10,x*1000,20,-y*1000,30,0,40,r*1000)
 def oval(s,x,y,w,h,k='l',fill=white):
    s.path([(x+w*cos(j*pi/20)/2,y+h*sin(j*pi/20)/2) for j in range(40)],k,True,fill)
 def text(s,x,y,st,size=.25,k='t',back=True,ang=0):
    size*=s.u;s.vec.append((k,'text',(x,y,st,size,ang),False,back,False))
    s.ent('TEXT',k,10,x*1000,20,-y*1000,30,0,40,size*754,1,safe(st),50,ang,7,'STANDARD',72,1,73,2,11,x*1000,21,-y*1000,31,0)
 def ent(s,typ,k,*args):s.dx.extend([0,typ,8,style[k][0],*args])
 def dim(s,start,end,edge,off,vert=False,lab=None):
    u=s.u
    def tr(a,b):return (b,a) if vert else (a,b)
    def ln(a,b,c,d):s.line(*tr(a,b),*tr(c,d),'c')
    for a in [start,end]:
        sig=1 if off>edge else -1
        ln(a,edge+sig*.078*u,a,off+sig*.133*u)
        ln(a-.069*u,off+.069*u,a+.069*u,off-.069*u)
    ln(start-.086*u,off,end+.086*u,off)
    s.text(*tr((start+end)/2,off-.152*u),lab or fmt(end-start),.217,'c',True,90 if vert else 0)
 def wall(s,axis,t,a,b,cuts=(),th=.15):
    def tr(x,y):return (x,y) if axis=='x' else (y,x)
    start=a
    for cut in list(cuts)+[(b,b,'')]:
        u,v,kind=cut
        if u>start:
            s.path([tr(start,t-th/2),tr(u,t-th/2),tr(u,t+th/2),tr(start,t+th/2)],'w',True,'344643')
        if kind in ('v','s'):
            c='v' if kind=='v' else 'd'
            for k0 in (-.032,.032):s.line(*tr(u,t+k0),*tr(v,t+k0),c)
            for k0 in (u,v,(u+v)/2):s.line(*tr(k0,t-.079),*tr(k0,t+.079),c)
            if kind=='s':s.line(*tr(u+.025,t+.099),*tr((u+v)/2,t+.099),'d')
        elif kind.startswith(('p','q')):
            sign=-1 if '-' in kind else 1;h=u if kind[0]=='p' else v;direction=1 if h==u else -1
            r=v-u;XX,YY=tr(h,t)
            s.line(XX,YY,*tr(h,t+r*sign),'d')
            pts=[tr(h+direction*r*cos(i*pi/40),t+sign*r*sin(i*pi/40)) for i in range(21)]
            s.path(pts,'d',include=False)
            a0,a1=[math.degrees(math.atan2(YY-y,x-XX))%360 for x,y in (pts[0],pts[-1])]
            if (a1-a0)%360>180:a0,a1=a1,a0
            s.ent('ARC','d',10,XX*1000,20,-YY*1000,30,0,40,1000*r,50,a0,51,a1)
        start=v
 def write(s,notes):
    k=s.k;vx,vy,w,h=s.vb
    camadas={l:v for l,v in style.items() if l not in ('pt','po',*elstyle) or v[0] in s.dx}
    head=[0,'SECTION',2,'HEADER',9,'$ACADVER',1,'AC1009',9,'$EXTMIN',10,vx*1000,20,-(vy+h)*1000,30,0,9,'$EXTMAX',10,(vx+w)*1000,20,-vy*1000,30,0,9,'$LUNITS',70,2,9,'$LUPREC',70,0,0,'ENDSEC',0,'SECTION',2,'TABLES',0,'TABLE',2,'LTYPE',70,1,0,'LTYPE',2,'CONTINUOUS',70,0,3,'Solid line',72,65,73,0,40,0.0,0,'ENDTAB',0,'TABLE',2,'LAYER',70,len(camadas)+1]
    for name,_,__,c in [('0','',0,7),*camadas.values()]:head.extend([0,'LAYER',2,name,70,0,62,c,6,'CONTINUOUS'])
    head.extend([0,'ENDTAB',0,'TABLE',2,'STYLE',70,1,0,'STYLE',2,'STANDARD',70,0,40,0,41,1,50,0,71,0,42,2.5,3,'txt',4,'',0,'ENDTAB',0,'ENDSEC',0,'SECTION',2,'BLOCKS',0,'ENDSEC',0,'SECTION',2,'ENTITIES'])
    def emit(x):return lim(x) if type(x)==float else str(x)
    dx=head+s.dx+[0,'ENDSEC',0,'EOF']
    (root/'CAD'/(s.code+'.dxf')).write_bytes(('\r\n'.join(map(emit,dx))+'\r\n').encode('ascii'))
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" role="img" aria-label="%s" stroke-linejoin="round" stroke-linecap="round">'%(' '.join(map(lim,s.vb)),s.name)]
    panel(0,0,420,297,white);panel(308,0,112,297,'f4f4ed')
    txt(14,13,'C A S A    D E    S Í T I O      /      B A H I A',9,'455e51','Helvetica-Bold')
    txt(296,13,'ESTUDO PRELIMINAR      /      R22',8,'697a71','Helvetica-Bold','right')
    txt(14,29,s.name,26,'193f37','Times-Roman')
    txt(296,28,s.sub,10,'a45733','Helvetica-Bold','right');rule(14,35,296,35)
    book.saveState();book.translate(14*mm,(297-38)*mm);book.scale(k*mm,-k*mm);book.translate(-vx,-vy)
    book.setLineJoin(1);book.setLineCap(1)
    for layer,kind,data,close,fill,dash in s.vec:
        nam,col,wt,_=style[layer];lw=wt/k
        book.setStrokeColor(ink(col));book.setLineWidth(lw)
        book.setDash([.99/k,.61/k],0) if dash else book.setDash()
        if kind=='text':
            x,y,msg,sz,ang=data;face='Helvetica-Bold' if layer in ('t','b','g') else 'Helvetica'
            book.saveState();book.translate(x,y);book.rotate(-ang);book.scale(1,-1);book.setFont(face,sz)
            width=book.stringWidth(msg,face,sz)+.05*s.u
            if fill:
                book.setFillColor(ink(white));book.rect(-width/2,-sz*.49,width,sz*1.02,stroke=0,fill=1)
            book.setFillColor(ink(col));book.drawCentredString(0,-sz*.337,msg);book.restoreState()
            halo='paint-order="stroke" stroke="#fffefa" stroke-width="%s"'%lim(sz*.2) if fill else ''
            svg.append(f'<text data-l="{layer}" transform="translate({lim(x)} {lim(y)}) rotate({-ang})" y="{lim(sz*.335)}" {halo} text-anchor="middle" font-family="Arial,sans-serif" font-weight="{700 if "Bold" in face else 400}" font-size="{lim(sz)}" fill="#{col}">{html.escape(msg)}</text>')
            continue
        if fill:book.setFillColor(ink(fill))
        sty='data-l="%s" stroke="#%s" stroke-width="%s" fill="%s" '%(layer,col,lim(lw),'#'+fill if fill else 'none')
        if dash:sty+='stroke-dasharray="%s %s" '%(lim(.99/k),lim(.61/k))
        if kind=='circle':
            x,y,r=data;book.circle(x,y,r,fill=int(bool(fill)),stroke=1)
            svg.append('<circle cx="%s" cy="%s" r="%s" %s/>'%(lim(x),lim(y),lim(r),sty))
        else:
            p=book.beginPath();p.moveTo(*data[0])
            for pt in data[1:]:p.lineTo(*pt)
            if close:p.close()
            book.drawPath(p,fill=int(bool(fill)),stroke=1)
            svg.append('<path d="M'+' L'.join(lim(x)+' '+lim(y) for x,y in data)+(' Z' if close else '')+'" '+sty+'/>')
    book.restoreState();svg.append('</svg>')
    (root/'Plantas'/(s.code+'.svg')).write_text('\n'.join(svg))
    rule(14,270,296,270)
    if s.code[:2] in ('29','30','31','32','33','34','35','38','41'):
     txt(14,281,'SEM ESCALA   /   A3',9,'18372e','Helvetica-Bold')
     txt(147,281,'Estudo de viabilidade   /   Conferir no projeto executivo',9)
    else:
     txt(14,281,'1 : %d   /   A3  •  100%%'%s.scale,9,'18372e','Helvetica-Bold')
     u=s.scale/100
     for i in range(5):
         d=u*k;panel(61+i*d,278,d,1.4,'1d453a' if i%2==0 else 'b8c8ba')
     txt(61,283,'0',7.6);txt(61+5*d,283,('%g'%(5*u)).replace('.',',')+' m',7.6,align='center')
     txt(147,281,'Cotas em metros   /   DXF 1:1 em milímetros',9)
    if s.code[:2] not in ('10','11','20','22','24','29','30','31','32','33','34','35','38','41'):
     txt(295,281,'N',10,'204436','Helvetica-Bold','right')
     for x,y in [(289,275),(287.5,280.2),(290.5,280.2)]:rule(x,y,289,283.3,'224739',.44)
    txt(319,18,('EL   /   ' if 24<int(s.code[:2])<36 else 'H + EL   /   ' if s.code[:2] in ('24','37','40') else 'ARQ   /   ')+s.code[:2],12,'a45733','Helvetica-Bold')
    txt(407,18,'28  DEZ  2026',8,'526457','Helvetica-Bold','right');rule(319,25,407,25)
    y=40
    for title,lines in notes:
        txt(319,y,title,13,'224338','Helvetica-Bold');y+=8
        for msg in lines:
            assert book.stringWidth(msg,'Helvetica',10.2)<88.5*mm, msg
            txt(319,y,msg,10.2,'40554b');y+=5.65
        y+=10
    assert y<255,(s.code,y)
    rule(319,258,407,258)
    txt(319,267,'P A R A   R E V I S Ã O',8,'99532d','Helvetica-Bold')
    txt(319,275,'Conferir cotas, instalações e estrutura antes da obra.',9)
    txt(319,281,'O arquivo editável acompanha esta prancha.',9)
    book.showPage();index.append([s.code,s.name,s.sub,notes])


def stairs(s):
 s.box(4.65,6.95,0,3.4,'m',warm)
 for u,n in [(4.65,9),(5.85,8)]:
    for i in range(n+1):s.line(u,1.1+2.3*i/n,u+1.1,1.1+2.3*i/n)
 s.box(5.75,5.85,1.1,3.4,'w','344643')
 s.path([(5.2,3.27),(5.2,.58),(6.4,.58),(6.4,3.23)],'d')
 s.path([(6.28,3.01),(6.4,3.23),(6.52,3.01)],'d')
 s.text(5.8,3.86,'ESCADA',.211)
def shelf(s,a,b,y,Y,steps=4,ma='m',f=wood):
 s.box(a,b,y,Y,ma,f)
 for i in range(1,steps):
    if b-a>=Y-y:
        x=a+(b-a)*i/steps;s.line(x,y,x,Y,ma)
    else:
        t=y+(Y-y)*i/steps;s.line(a,t,b,t,ma)
def basin(s,x,y):
 s.oval(x,y,.411,.31);s.circ(x,y,.024,'l');s.circ(x,y-.195,.023,'l')
def wc(s,x,y):
 s.box(x-.192,x+.192,y,y+.192,'l',white)
 s.oval(x,y+.404,.367,.514);s.oval(x,y+.408,.26,.34)
def spray(s,x,y,X):
 s.line(x,y,X,y,'l');s.circ(X,y,.122,'l');s.circ(X,y,.024,'l')
def chair(s,x,y):
 s.box(x-.223,x+.223,y-.21,y+.21,'m',white)
 s.line(x-.198,y+.16,x+.198,y+.16)
def bed(s,x,X,y,Y,side=0):
 s.box(x,X,y,Y,'m',white)
 if side==0:
    for v in [x+.49,X-.49]:s.box(v-.39,v+.39,y+.08,y+.47,'m',warm)
    s.box(x,X,y+.539,Y,'m','eae8df');s.line(x,y+.79,X,y+.79)
 else:
    n=2 if Y-y>1.25 else 1
    for j in range(n):
        start=(X-.47 if side==1 else x+.071);s.box(start,start+.4,y+.09+(Y-y)*j/n,y-.09+(Y-y)*(j+1)/n,'m',warm)
    p=X-.54 if side==1 else x+.54;s.box(min(p,x if side==1 else X),max(p,x if side==1 else X),y,Y,'m','eae8df')
    s.line(p-.21*side,y,p-.21*side,Y)
def dims(s,bot,segments,low=0):
 s.dim(-.15,11.85,-.15,-1.72)
 for a,b in [(0,4.5),(4.65,6.95),(7.10,11.70)]:s.dim(a,b,-.15,-.88)
 s.dim(-.15,bot,11.85,13.91,True)
 for a,b in segments:s.dim(a,b,11.85,12.97,True)
def cozinha(s):
 d=P['despensa']
 s.wall('y',1.09,5.35,6.94,th=.12)
 s.wall('x',6.88,1.15,4.5,[(1.46,2.42,'s')],.12)
 s.box(1.425,2.455,6.755,6.803,'d',wood)
 shelf(s,*d['estante'],4,'m',white)
 s.text(2.807,6.255,'DESPENSA',.202)
 s.box(*d['mesa'],'m',wood)
 for x in d['bancos']:s.circ(x,8.21,.19,'m',white)
def detalhe():
 s=Sheet('18-Despensa','Cozinha e despensa','TÉRREO    /    DETALHE COMUM',25,(2.23,7.75))
 s.box(0,4.5,5.35,10.05,'base','faf7ef')
 s.wall('x',5.275,0,4.5);s.wall('x',10.125,0,4.5)
 s.wall('y',-.075,5.2,10.2,[(6.3,7.2,'p-'),(8.2,9.4,'v')])
 s.wall('y',4.575,5.2,10.2,[(6.95,7.75,'p-')])
 cozinha(s)
 s.box(.04,.59,7.94,9.47,'m',white);s.box(.02,3.55,9.47,10.04,'m',white);s.box(3.689,4.436,9.303,9.997,'m',wood)
 for x in (1.76,2.14):
    for y in (9.62,9.83):s.circ(x,y,.086)
 s.box(.139,.484,8.322,9.051,'l',wet);s.circ(.319,8.680,.049,'l')
 s.text(2.815,5.615,'ALVENARIA BRANCA',.24,'a')
 s.text(2.33,8.21,'CAFÉ',.238);s.text(2.30,9.07,'COZINHA',.288)
 s.text(-.69,6.758,'GOURMET',.203,'a');s.text(5.427,7.362,'CIRCULAÇÃO',.202,'a')
 s.path([(2.54,6.632),(3.31,6.632),(3.20,6.58),(3.31,6.632),(3.20,6.68)],'d')
 s.dim(0,1.03,5.18,4.952);s.dim(1.15,4.50,5.18,4.952)
 s.dim(5.35,6.82,4.65,4.999,True);s.dim(5.819,6.82,4.3,4.042,True,'1,00')
 s.dim(1.46,2.42,6.96,7.262);s.dim(6.94,7.91,2.84,3.242,True);s.dim(8.51,9.47,2.85,3.245,True)
 s.dim(0,4.50,10.21,10.56);s.dim(5.35,10.05,-.16,-1.142,True)
 s.write([('Ambiente fechado',['A porta de correr fica pela face interna.','O vão bruto mede 0,96 m. A folha de','madeira esconde as prateleiras da sala.','Ver imagens F10 e F47.']),('Prateleiras',['3,32 × 0,45 m de alvenaria branca.','A faixa livre tem cerca de 1 m no centro.','Trilho e folha reduzem a medida local.','Verificar ventilação e ferragens.']),('Mesa para dois',['Tampo de 1,00 × 0,60 m e dois bancos.','Folga de 0,97 m até a parede frontal','e de 0,96 m até a bancada. Medidas sem','considerar o uso simultâneo por pessoas.']),('Suíte 1',['O limite da suíte permanece em seu eixo.','A passagem lateral atende a varanda.','Conferir obra, rodapés e eletrodomésticos.'])])
def ground(v,infra=False):
 b=v=='B';c=v=='C';s=Sheet({'C':'03','A':'06','B':'15'}[v]+'-Terreo-'+v,('Térreo   /   Social e suíte 2' if c else 'Térreo   /   Social '+v),'±0,00 m     •     '+('PRINCIPAL   /   C' if c else 'ALTERNATIVA'),100,(4.42,9.03))
 w=s.wall;tx=s.text;box=s.box
 box(-.15,11.85,-.15,17.35,'base','faf7ef');box(-3.85,-.15,-.95,10.2,'base',warm)
 box(-.15,5.45,17.35,19.35,'base',warm)
 box(0,2.4,0,1.8,'base',wet);box(0,4.5,5.35,10.05,'base',wet);box(*P['social']['perimetro'],'base',wet)
 for x in [.02,5.34]:box(x-.079,x+.079,19.11,19.27,'w','344643')
 hall=[(11,14,'v'),(14.6,16.6,'v')]
 w('y',-.075,-.15,17.35,[(.4,.9,'v'),(1.95,2.8,'v'),(6.3,7.2,'p-'),(8.2,9.4,'v')]+hall)
 w('y',11.775,-.15,17.35,[(.30,1.1,'v'),(3.25,4.1,'v'),(5.75,7.05,'v'),(8.4,9.4,'v')]+hall)
 w('x',-.075,0,11.7,[(2.9,4.1,'v'),(8.85,10.25,'v')]);w('x',17.275,0,11.7,[(.15,4.35,'v'),(4.35,5.47,'p-'),(5.47,11.55,'v')])
 w('x',1.875,0,4.5,[(.95,1.65,'p-'),(2.75,4.3,'s')]);w('y',2.475,0,1.8)
 w('x',5.275,0,4.5);w('y',4.575,0,10.05,[(4.3,5.1,'q-'),(6.95,7.75,'p-')])
 w('x',10.125,0,4.65)
 w('y',7.025,0,10.05,[(3.45,4.25,'q+'),(4.6,5.4,'p+')])
 w('x',4.375,7.1,11.7);w('x',7.825,7.1,11.7,[(9.57,10.49,'s')] if c else [])
 for a,y,e,u,f in [(0,3.25,3.25,2.15,3.07),(5.56,7.75,5.56,5.754,6.674)]:
    w('x',e,7.1,8.58,th=.12);w('y',8.64,a,y,[(u,f,'s')],.12)
    shelf(s,7.1,7.65,a+.075,y-.075,f=white)
    tx(8.109,(a+y)*.5,'CLOSET',.196,ang=90)
 shelf(s,2.56,3.93,.035,.45,3,f=white);shelf(s,3.94,4.49,.17,1.78,2,f=white)
 tx(3.255,1,'CLOSET',.195);tx(1.61,1.045,'BANHO',.188)
 wc(s,1.45,.026);box(1.82,2.36,1.2,1.76,'l',white);basin(s,2.09,1.48);s.line(.93,.04,.93,.98,'v');spray(s,.07,.51,.3)
 stairs(s);tx(5.8,6.985,'CIRCULAÇÃO',.225,ang=90)
 bed(s,.02,2.02,2.95,4.55,-1);bed(s,9.78,11.68,1.25,2.65,1);bed(s,9.78,11.68,4.55,5.45,1)
 box(11.1485,11.6515,5.819,7.369,'m',wood);box(10.76,11.18,6.384,6.83,'m',white);s.line(10.817,6.41,10.817,6.81)
 for x,y,n in [(3.14,3.528,'SUÍTE 1'),(9.95,3.36,'QUARTO' if c else 'QUARTO A'),(9.744,6.19,'SUÍTE 2' if c else 'QUARTO B')]:tx(x,y,n)
 if b:
    pa=P['socialB'];a,f=pa['porta'];w('x',10.125,6.95,11.70,[(a-.025,f+.025,'s')])
    box(*pa['bancada'],'l',white)
    basin(s,7.55,8.21)
    wc(s,*pa['vaso']);s.line(9.05,7.996,9.05,8.787,'l');box(*pa['box'],'l','d5e8e3')
    s.line(10.304,7.93,10.304,8.94,'v');s.line(10.937,7.99,10.937,8.47,'l');s.circ(10.937,8.47,.137,'l')
    shelf(s,11.266,11.65,8.03,9.07,6)
    s.circ(*pa['manobra'],'n',None,True);tx(8.4,9.24,'Ø 1,50',.195,'a')
    tx(9.83,9.46,'SOCIAL B',.236);tx(7.743,10.469,'0,90',.194,'a')
 else:
    w('y',9.375,7.90,10.05);w('x',10.125,6.95,11.70,[(8.32,9.19,'s')] if c else [(8.35,9.15,'p-'),(9.65,10.45,'q-')])
    wc(s,8.75,7.924)
    if c:
        box(9.858,10.242,9.83,10.022,'l',white);s.oval(10.05,9.618,.367,.514);s.oval(10.05,9.614,.26,.34)
        box(10.49,11.456,7.68,7.726,'d',wood);box(7.404,8.32,10.224,10.27,'d',wood)
        tx(10.024,7.331,'PRIVATIVO',.167,'a')
    else:wc(s,10.05,7.924)
    exhaust(s,1)
    for x in (7.41,11.385):box(x-.26,x+.26,9.14,9.70,'l',white);basin(s,x,9.42)
    for x,sg in [(7.18,1),(11.62,-1)]:spray(s,x,8.41,x+.229*sg);s.line(x+sg*(1.025 if c else .858),7.939,x+sg*(1.025 if c else .858),8.881,'v')
    tx(8.25,9.061,'SOCIAL 1',.198);tx(10.37,8.981,'BANHO S2' if c else 'SOCIAL 2',.182)
 cozinha(s)
 box(.04,.59,7.94,9.47,'m',white);box(.02,3.55,9.47,10.04,'m',white);box(3.689,4.436,9.303,9.997,'m',wood)
 for x in (1.76,2.14):
    for y in (9.62,9.83):s.circ(x,y,.086)

 tx(2.13,8.887,'COZINHA')
 box(.6,3.6,13,14,'m',wood)
 for j in range(4):
    for y in (12.704,14.296):chair(s,.975+j*.75,y)
 for x in (.313,3.887):chair(s,x,13.5)
 tx(2.16,12.008,'JANTAR');tx(5.83,13.51,'SALÃO',.287);tx(5.83,13.92,'pé-direito duplo',.195,'a')
 box(7.566,11.318,12.927,16.115,'m','eee5d6');shelf(s,8.4,11.4,16.19,17.06,3,'m',white);shelf(s,10.57,11.41,13.335,16.105,3,'m',white)
 box(7.75,8.59,13.59,14.55,'m',white);box(9,10.1,14.13,15.23,'m',wood);tx(9.53,12.282,'ESTAR')
 for x in (2,5.85,9.7):
    for y in (11.6,15.6):box(x-.13,x+.13,y-.13,y+.13,'n')
 tx(2.53,18.39,'VARANDA');tx(8.657,18.34,'RAMPA  /  6,10 m',.216,'a')
 box(-.78,-.18,.18,2.84,'m',white);box(-3.45,-2.73,4.32,5.26,'m',wood);box(-2.6,-1.7,6.6,8.5,'m',wood)
 for y in (6.91,7.55,8.18):
    for x in (-2.919,-1.381):chair(s,x,y)
 tx(-2.3,1.678,'LAVANDERIA',.217);tx(-2.25,5.98,'GOURMET',.221)
 dims(s,17.35,[(0,4.3),(4.45,7.75),(7.9,10.05),(10.20,17.20)])
 s.dim(-3.85,-.15,-.95,-1.72);s.dim(-.15,5.45,19.35,20.04);s.dim(5.60,11.7,17.35,20.04)
 s.dim(-.95,10.20,-3.85,-4.72,True);s.dim(17.35,19.35,-.15,-.94,True)
 if infra:return s
 if c:

    s.box(11.85,12.17,4.34,5.52,'eq','294953');s.text(12.49,4.93,'QFV',.165,'eq',True,90)
 s.write([('Acessos   /   '+v,(['Social 1 pelo salão, com exaustão EX1.','O antigo Social 2 atende só à suíte 2.','Uma cuba e ducha de 1,10 × 1,155 m cada.','EX1 segue pelo forro até a fachada.'] if c else ['Um ambiente de 4,60 × 2,15 m.','Uma cuba e ducha de 1,40 × 1,55 m.','Porta de correr com 0,90 m livres.','Círculo de giro desenhado para conferência.'] if b else ['Dois acessos independentes pelo salão.','Cada unidade tem uma cuba, vaso e ducha.','A divisória central ocupa 0,15 m.','Mesma envoltória da solução B.'])),('Área íntima',['Suíte 1 com banho próprio e closet.','Quarto e suíte 2 com 0,93 m nos closets.' if c else 'Closets menores com passagem de 0,93 m.','Closets com reboco e interiores brancos.']),('Convivência',['Salão aberto à varanda e à galeria superior.','Despensa fechada. Ver detalhe na folha 18.','A faixa lateral reúne lavanderia e gourmet.']),('Como comparar',['Compare as folhas 03, 06 e 15.','Detalhe da suíte 2 na folha 17.','Sentidos de giro das portas são indicativos.'])])
def upper(v,infra=False):
 b=v=='I';s=Sheet(('04' if b else '07')+'-Mezanino-'+v,'Mezanino   /   Suíte '+v,'+2,95 m     •     '+('PRINCIPAL' if b else 'ALTERNATIVA'),100,(5.85,7.7));w=s.wall;tx=s.text;box=s.box
 box(-.15,11.85,10.05,17.35,'n',white,True);box(0,11.7,0,10.05,'base','f9f6ed')
 box(0,4.5,0,3.6,'base',wet);box(7.1,8.75,6.05,7.6,'base',wet)
 w('y',-.075,-.15,10.05,[(.30,2.6,'v'),(6.9,7.55,'v'),(8,9.6,'v')])
 w('y',11.775,-.15,10.05,[(1,1.8,'v'),(6.45,7.25,'v'),(8,9.6,'v')])
 w('x',-.075,0,11.70,[(3.55,4.35,'v')]);w('x',10.125,0,4.65)
 w('y',4.575,0,10.05,[(8.9,9.75,'q-')])
 for y,a,e in [(3.675,3.6,4.4),(6.075,3.65,4.45)]:w('x',y,0,4.5,[(a,e,'s')])
 s.line(4.65,10.018,11.7,10.018,'v');s.line(4.65,9.957,11.7,9.957,'v')
 w('y',7.025,0,7.75,[(4.6,5.45,'q+'),(6.45,7.2,'p+')]);w('x',5.975,7.1,11.7);w('y',8.825,6.05,7.60);w('x',7.675,7.1,11.70,[(9.6,10.45,'q-')])
 w('y',3.275,.014,1.75);w('x',1.675,3.35,4.485,[(3.5,4.3,'p+')]);wc(s,3.925,.033);exhaust(s,2)
 box(.3,3.2,3.031,3.591,'l',white)
 for x in (1,2.5):basin(s,x,3.311)
 if b:
    x,X,y,Y=P['suite']['banheira']
    def curve(q):return math.copysign(abs(q)**.472,q)
    for rx,ry in [((X-x)/2,(Y-y)/2),(.59,.87)]:
        s.path([(.775+rx*curve(cos(i*pi/40)),1.2+ry*curve(sin(i*pi/40))) for i in range(80)],'l',True,white)
    for q in (.483,1.067):
        box(q-.24,q+.24,.43,.76,'l',wet);box(q-.207,q+.207,.34,.516,'l','64867a')
    s.circ(.775,1.554,.055,'l');s.circ(.061,1.27,.038,'d');s.line(.061,1.27,.342,1.27,'d')
    box(*P['suite']['box'],'l','d6e7e3');s.line(2.50,1.556,3.19,1.556,'v');s.line(2.61,.07,2.61,.299,'l');s.circ(2.61,.299,.107,'l')
    s.dim(.25,2.15,-.16,-1.02,True);s.dim(.1,1.45,-.19,-1.17);s.dim(1.7,3.20,-.19,-1.17)
 else:
    spray(s,.07,.68,.30);s.line(0,1.35,1.05,1.35,'v');s.line(2.15,1.35,3.2,1.35,'v')
 if not b:spray(s,3.13,.68,2.9)
 tx(2.17,2.218,'BANHO '+v,.239)
 shelf(s,.535,3.5,3.754,4.304,4,f=white);shelf(s,.535,3.5,5.446,5.996,4,f=white);shelf(s,.008,.535,3.754,5.996,3,f=white)
 s.line(4.434,4.353,4.434,5.403,'v');tx(4.181,4.86,'ESPELHO',.166,'v',ang=90)
 tx(2.25,4.869,'CLOSET');bed(s,1.1,3.03,6.15,8.18)
 for x in (.652,3.47):box(x-.28,x+.28,6.24,6.75,'m',wood)
 tx(2.06,9.045,'SUÍTE MASTER')
 stairs(s);box(7.515,11.285,.04,.14,'m','344643');box(7.45,11.35,1.28,4.08,'m','e6e5da')
 shelf(s,7.6,11.2,3.42,4.33,4,'m',white);box(8.7,10.1,2.3,2.9,'m',wood)
 tx(9.4,1.809,'SALA DE VÍDEO');tx(9.4,5.025,'P02   /   acesso',.195,'a');box(11.59,11.694,.94,1.86,'qa','bc5036');tx(11.18,1.4,'P01',.174,'qa')
 wc(s,8.2,6.08);box(8.18,8.70,7,7.559,'l',white);basin(s,8.438,7.284);tx(7.69,7.307,'LAVABO',.171)
 shelf(s,8.95,11.62,6.10,6.59);tx(10.364,6.987,'ROUPARIA',.208)
 box(7.244,8.744,7.807,8.257,'m',wood);box(7.34,8.648,7.988,8.21,'m',white)
 for i in range(17):s.line(7.34+i*.077,7.988,7.34+i*.077,8.21,'m')
 box(7.69,8.298,8.463,8.831,'m',white);tx(7.994,9.119,'TECLADO',.169,'a')
 shelf(s,10.734,11.634,7.854,9.854,2,'m',white);box(11.453,11.634,7.854,9.854,'m',wood)
 box(8.75,10.59,8.92,9.778,'m','e4ebe2');s.circ(9.089,7.932,.132,'m',wood)
 tx(6.303,8.55,'GALERIA');tx(8.415,10.5,'guarda-corpo',.194,'a');tx(5.85,13.402,'VAZIO SOBRE O SALÃO',.285);tx(5.85,13.85,'projeção do pavimento térreo',.199,'a')
 dims(s,10.20,[(0,5.9),(6.05,7.60),(7.75,10.05)])
 for a,e in [(0,3.6),(3.75,6),(6.15,10.05)]:s.dim(a,e,-.15,-1.93,True)
 s.dim(0,3.2,-.15,-2.53);s.dim(3.35,4.5,-.15,-2.53)
 if infra:return s
 s.write([('Suíte '+v,(['Banheira de casal de 1,90 × 1,35 m.','Ducha aberta de 1,50 × 1,55 m.','Vidro de 0,69 m na lateral do sanitário.','Duas cubas e vaso com porta e EX2.'] if b else ['Duas duchas em lados opostos do box.','Abertura de 1,10 m entre os painéis de vidro.','A janela, bancada e nicho do vaso permanecem.'])),('Circulação',['Closet de 4,50 × 2,25 m entre banho e suíte.','Passagem de 1,14 m entre frentes abertas.','Espelho à direita ao chegar da suíte.']),('Lazer',['Sala de vídeo com tela de 3,77 m e sofá.','Persiana e vedação na prancha 36.','Sofá lateral, porta da rouparia livre.']),('Como comparar',['Compare ARQ 04 com ARQ 07.','Conferir estrutura, impermeabilização,','esquadria, privacidade e instalações.'])])


def basement(infra=False,morar=False):
 s=Sheet('02-Subsolo','Subsolo','−2,95 m     •     GARAGEM E TRABALHO',100,(5.84,8.61)) if not morar else Sheet('39-Moradia','Morar no subsolo','FASE 04   /   SUJEITA A APROVAÇÃO',100,(5.84,8.61))
 tx=s.text;w=s.wall;box=s.box
 box(-.3,12,-.3,17.35,'base','f8f6f0');box(0,4.6,-1.479,-.3,'l',water)
 w('x',-.15,0,11.7,[(.5,4.1,'v'),(7.6,11,'v')],.3);w('y',-.15,-.3,17.35,th=.3);w('y',11.85,-.3,17.35,[(.8,4.4,'v'),(6,9.4,'v')],.3)
 w('x',17.275,0,11.7,[(5.6,11.7,'s')]);w('x',5.525,0,4.50);w('y',4.575,0,10.05,[(3.4,5.45,'v')]);w('y',7.025,0,5.35)
 w('x',5.275,7.1,11.70,[(7.21,8.15,'s'),(9.43,10.39,'p-')]);w('x',10.2,0,11.7,([(1,1.9,'p-')] if morar else [(1,1.9,'p-'),(5.6,9.6,'s')]),.3)
 stairs(s);shelf(s,.04,.41,1.63,4.5,3);box(*P['escritorio']['mesa'],'m',wood);chair(s,3.224,2.22)
 for a,b,c,d in [(4,1.3,4.184,1.88),(4.184,1.92,4.184,2.52),(4.184,2.56,4,3.14)]:s.line(a,b,c,d,'eq')
 s.box(3.79,3.94,2,2.44,'n',white)
 if not infra:
    tx(1.82,3.26,'CARPETE MODULAR',.188,'a');tx(1.82,1.16,'VISOR LIVRE',.205,'v')
 box(2.338,3.234,3.776,4.914,'m',white);banho22(s)
 if morar:
    q=P['moradia']
    box(*q['cama'],'m',white);box(7.71,9.12,.66,2.02,'p','c9d8c0')
    for y in [1,1.68]:box(7.26,7.62,y-.277,y+.277,'m','eeeade')
    for x in [10.204,11.07]:
        box(x-.426,x+.426,.325,2.295,'m',white);box(x-.393,x+.393,.939,2.263,'p',garden);box(x-.3,x+.3,.419,.787,'m',white)
    tx(10.658,1.672,'BICAMA',.157)
    box(*q['jantar'],'m',wood)
    for x in [8.42,9.03]:
        for y in [6.68,7.86]:chair(s,x,y)
    box(*q['sofa'],'m','c5d1c0');box(11.43,11.66,6.01,8.19,'p',garden)
    box(*q['cozinha'],'m',wood);box(5.61,6.31,9.33,10.03,'m',white)
    box(7,7.64,9.52,9.928,'v',water);box(8.37,8.99,9.51,9.92,'eq',white)
    for x in [8.55,8.819]:s.circ(x,9.71,.105,'eq')
    box(10.13,10.73,9.44,10.02,'m',white);s.circ(10.43,9.73,.207,'m')
    tx(8.46,9.023,'COPA E LAVAGEM',.203)
    tx(7.52,10.81,'FECHO CONTÍNUO ATÉ A LAJE',.187,'a')
    s.path([(7.61,6.33),(5.22,6.33),(5.22,3.62)],'p',dash=True)
    s.path([(5.08,3.84),(5.22,3.61),(5.36,3.84)],'p')
    tx(5.84,4.73,'ACESSO',.181,'p');tx(5.85,5.04,'PELA ESCADA',.173,'p')
    box(12.02,12.79,.15,10.09,'v','e2ecee');tx(12.403,5.23,'POÇO INGLÊS    /    VALIDAR ABERTURAS',.186,'v',True,90)
    tx(2.21,3.31,'SEM DORMITÓRIO',.177,'a') if infra else None
    tx(7.97,4.19,'WC',.14)
 else:
    box(6,9.4,7.15,7.95,'m',wood);shelf(s,7.223,10.888,.087,.56);shelf(s,11.12,11.65,.62,5.03)
 shelf(s,.015,.612,11.04,16.9,5,'m','d3d9d4')
 for x in (5.63,8.65,11.65):s.line(x,11.75,x,17,'n',True)
 for x in (7.12,10.17):box(x-.84,x+.84,12.125,12.295,'m','dbd6cb');tx(x,14.487,'VAGA',.21,'a')
 for x,y,lab in [(1.82,2.84,'ESCRITÓRIO'),(9.985,2.425,'QUARTO' if morar else 'DEPÓSITO'),(2.24,7.884,'CASA TÉCNICA'),(9.41,6.074,'ESTAR' if morar else 'OFICINA'),(3.25,13.973,'GARAGEM')]:tx(x,y,lab)
 tx(2.3,-.914,'LAGO  /  VISOR DE 3,60 m',.221);tx(1.085,13.861,'prateleiras de alvenaria',.194,'a',ang=90);tx(8.63,17.992,'ACESSO PELA RAMPA',.224,'a')
 s.dim(-.3,12,-.3,-2.103);s.dim(-.30,17.35,12,13.81,True)
 for a,b in [(0,5.20),(5.35,10.05),(10.35,17.20)]:s.dim(a,b,12,12.981,True)
 for a,b in [(0,4.50),(4.65,6.95),(7.10,11.7)]:s.dim(a,b,17.35,18.586)
 s.dim(5.60,11.70,18.67,19.48)
 if infra:return s
 quadros18(s)
 if morar:
    s.dim(7.1,8.85,0,-.981)
    s.write([('Uma mudança provisória',['O depósito recebe o quarto e a oficina,','a sala, a copa e a lavagem. Armários soltos.','Casal e bicama aberta. Confirmar lotação.','O escritório não entra como dormitório.']),('Banho permanente',['1,75 × 2,40 m entre faces de alvenaria.','Porta de correr pelo lado da antiga oficina.','Ducha aberta com uma folha fixa de vidro.','Recalques distintos na folha 40.']),('Acesso protegido',['Entrada pela caixa de escada coberta.','Vedar o vão da garagem até a laje.','Ar independente. Avaliar incêndio, CO,','fuga, acessibilidade, luz e ventilação.','O poço de 80 cm pode exigir ampliação.']),('Condição de mudança',['Exigir aprovação de uso residencial e parcial.','Testar drenagem, esgoto, energia e laje.','Desocupar antes de içar ou montar acima.','Sem liberação, morar apenas no térreo.'])]);return
 s.write([('Chegada',['Rampa de 6,10 × 15,00 m.','Acesso frontal à garagem no subsolo.','Prateleiras abertas em alvenaria à esquerda.']),('Área de trabalho',['Banho de apoio de 4,20 m². Ver folha 40.','Mesa lateral de 2,20 m com três telas.','Visor livre de 3,60 × 1,40 m.','Carpete modular sobre base seca.','Oficina com bancada e depósito ao fundo.']),('Infraestrutura',['Arrimos laterais de 0,30 m no estudo.','Reservas enterradas fora da casa.','Ver a implantação hidráulica na ARQ 08.']),('Pontos de revisão',['Compatibilizar arrimo, visor, drenagem,','ventilação e impermeabilização.','A planta não dimensiona esses sistemas.'])])
def roof():
 s=Sheet('05-Cobertura','Cobertura','10°     •     CAIMENTO AO NORTE',110,(4.281,8.60))
 s.box(-4.04,-.15,-1.15,10.39,'r',warm);s.box(-.65,12.35,-.76,19.50,'r','f5f6f4')
 for j in range(32):s.line(-.45+.4*j,-.76,-.45+.4*j,19.5,'base')
 for j in range(24):s.line(-4.04,-.87+.48*j,-.65,-.87+.48*j,'base')
 A=P['acesso']
 for n,x,y,a,b,c,d in G['elementos']:
    if n.startswith('FV •'):
        a,b,c,d=A['modulos'][int(n.split('•')[1].split()[0])-1];x=(a+b)/2;y=(c+d)/2
        s.box(a,b,c,d,'fv','d6e2e7');s.line(x,c,x,d,'fv');s.line(a,y,b,y,'fv');s.text(x,y,n.split('•')[1].split()[0],.186,'fv')
    elif n.startswith('Coletor'):s.box(a,b,c,d,'h','f1e0c3')
    elif n.startswith(('Faixa','Claraboia')):s.box(a,b,c,d,'v',water);s.line(a,c,b,d,'v')
 s.box(3.91,7.74,-.89,2.64,'w',wood);s.text(5.82,.61,'TORRE');s.text(5.82,1.05,'1.000 L  +  boiler',.197,'a')
 s.box(*A['patamar'],'pt','bcddd0');s.box(5.18,5.84,-2.53,-2.24,'d',wood)
 s.line(6.38,-.756,7.35,-.756,'d');s.line(10.12,-1.51,11.12,-1.51,'a');s.text(12.69,-1.51,'VER 11 E 23',.222,'a')
 for i,(x,X,y,Y) in enumerate(A['passarelas']):
    s.box(x,X,y,Y,'pt','b5ded0')
    if i%2:
        s.text(5.85,(y+Y)/2,'T%d   /   0,90 m'%((i+1)//2),.231,'t',False)
        for xx in [x+.09,X-.17]:s.box(xx,xx+.08,y+.05,Y-.05,'po','c8662f')
    else:
        for yy in (y+.5,Y-.5):s.path([((x+X)/2-.17,yy-.15),((x+X)/2,yy+.09),((x+X)/2+.17,yy-.15)],'pt')
 s.line(8.98,-.75,9.88,-.75,'po');s.text(7.36,-1.49,'PATAMAR',.234,'t',False)
 s.box(-.66,12.36,19.51,19.7,'h','f1e0c3')
 s.text(-2.41,4.63,'GOURMET',.241,ang=90);s.text(5.85,20.07,'CALHA NORTE',.216,'a')
 for x in (-.115,11.91):s.circ(x,19.26,.095,'h')
 s.dim(-.65,12.35,-1.15,-3.22);s.dim(-4.04,-.65,-1.15,-3.22);s.dim(-.76,19.50,12.35,13.43,True)
 s.line(14.51,4.06,14.51,13.28,'d');s.path([(14.29,12.83),(14.51,13.28),(14.73,12.83)],'d');s.text(14.976,8.575,'10°  /  NORTE',.255,'a',ang=90)
 s.write([('01   /   Chegada pelo sul',['Escada externa e patamar em +7,59 m.','Portão de correr na extremidade oeste.','A porta da torre continua independente.','Ver os detalhes nas folhas 11 e 23.']),('02   /   Faixas em verde',['Piso vazado de 0,90 m nominal em planta.','T1 atende à frente dos coletores térmicos.','T2 desvia das superfícies translúcidas.','T3 precede a última fila deitada.','O acesso termina antes da calha norte.']),('03   /   Conjunto solar',['Em azul, 46 módulos em pé e 5 deitados.','51 × 600 Wp = 30,6 kWp nominais.','Três coletores de água quente em ocre.','Validar vento, sombras e recuos de borda.','A quantidade final pode mudar.','FV 01 a 03 ficam a 3,03 m de T1 em planta.']),('04   /   Segurança em estudo',['Sem pisar nas telhas, placas ou claraboias.','Prever proteção contra quedas, inclusive','nas pontas, e apoios na estrutura da casa.','Prever acesso complementar aos módulos','fora de alcance. Ver memorial e cena 31.'])])


def site(waterplan=False):
 hyd=waterplan
 s=Sheet('08-Agua' if hyd else '01-Implantacao','Reservas e recalque' if hyd else 'Implantação','REDES INDEPENDENTES' if hyd else '60 × 80 m     •     4.800 m²',400,(8,20.1))
 box=s.box;tx=s.text;circ=s.circ;ln=s.line
 box(*P['lote'],'n','fafbf7' if hyd else 'f7f8ed')
 if not hyd:
    for n,x,y,*rest in G['elementos']:
        if n.startswith(('Pomar','Bananeira')) and -21.97<x<38 and -20<y<60:
            r=1.62 if 'Pomar' in n else .9
            if 'sombra' in n:r=3.48
            circ(x,y,r,'p','dce8cf');circ(x,y,r*.12,'p','75936b')
    box(13.70,23.70,49.64,54.22,'z',warm)
    for x in (16.2,18.7,21.2):ln(x,49.64,x,54.22,'n')
    s.path([(10.62,46.45),(15,49.65),(14.75,54.20),(10.49,51.35)],'z',True,warm)
 box(5.6,11.70,17.35,32.35,'z',warm)
 box(5.6,11.70,32.35,35.5,'z',warm)
 box(6.65,10.65,35.5,52,'z',warm)
 box(2.61,5.12,19.35,36.20,'z',warm)
 box(5.01,6.86,35.5,36.2,'z',warm)
 for i in range(22):ln(2.75,19.35+i*.763,4.99,19.35+i*.763,'z')
 ln(8.65,31,8.65,20.6,'d');s.path([(8.1,21.91),(8.65,20.6),(9.2,21.91)],'d')
 s.path([(.65,59.79),(5.63,53.82),(6.65,52),(10.65,52),(11.67,53.82),(16.65,59.79)],'z',True,warm)
 for xx,sign in ((-22,1),(38,-1)):
    v=8.65-sign*8;u=8.65-sign*3.02
    s.path([(xx,-19.93),(xx,59.79),(v,59.79),(u,53.82)],'w')
    box(u-.45,u+.45,53.37,54.27,'w','344643')
 ln(5.63,53.82,11.67,53.82,'d');ln(-22,-19.82,38,-19.82,'v')
 ln(-22,-19.32,38,-19.32,'n',True);tx(5.16,-17.53,'FUNDOS   /   MATA',.221)
 tx(8.65,62.18,'RUA   /   NORTE',.261)
 box(-.15,11.85,-.15,17.35,'w',wood);box(-.15,5.45,17.35,19.35,'m',warm);box(-3.85,-.15,-.95,10.2,'w',warm)
 s.path(G['lago'],'l',True,water)
 box(-10.87,-4.36,-.55,11.38,'p',garden)
 for j in range(6):box(-10.15,-4.85,.16+j*1.86,1.296+j*1.86,'p','cbdabf')
 box(30,32.4,-18,-10,'p','c4d1b7');tx(34.31,-13.76,'TEvap',.207,'a',ang=90)
 box(21,36,-5,15,'n',garden,True);ln(28.5,-5,28.5,15,'n',True);box(26.5,30.50,-7,-4,'m',wood)
 box(20,36,25,49,'n',garden,True);box(31.5,35,26,29,'m',wood)
 tx(28.51,-2.01,'GALINHEIRO',.224);tx(28.34,37.37,'CABRAS',.235)
 box(*P['tanque'],'l',water);tx(24.07,-9.69,'TILÁPIAS',.245)
 tx(6,6.7,'CASA',.31);tx(-7.61,5.7,'HORTA',.224,ang=90);tx(-3.07,-4.3,'LAGO',.235)
 for x,y in P['ciprestes']:circ(x,y,.979,'p','527155')
 circ(-2.58,16.4,1.34,'m','dedcc5')
 for idx,c in [('P1','b'),('C1','g')]:
    x,y,ra,L=A[idx];circ(x,y,ra,c,'dbeaf4' if idx=='P1' else 'd1eae1')
    if not hyd:tx(x,y,idx,.18,c)
 jardim(s,hyd)
 if not hyd:
    for n,x,y,*_ in G['elementos']:
        if n.startswith('Galinha'):circ(x,y,.138,'a','b09268')
        if n.startswith('Cabra'):s.oval(x,y,1.05,.49,'m',wood)
    box(*P['lazer'],'p','edf3df',True)
    for y in (19.7,27.9):box(-7.82,-5.58,y-.21,y+.21,'m',white)
    tx(-6.69,23.8,'BRINCAR',.233)
    c=P['praca'];x,y=c['centro'];circ(x,y,c['raio'],'z','f3e2cd');circ(x,y,c['fonte'],'v',water)
    x,y=c['banco'];s.path([(x+.729*a-.684*b,y-.684*a-.729*b) for a,b in [(-1,-.28),(1,-.28),(1,.28),(-1,.28)]],'d',True,'a96940')
    for j in range(13):
        x=-5.36+j*.637;y=36+.59*sin(pi*j/12);box(x-.25,x+.25,y-.43,y+.43,'z',warm)
    tx(-9,40.12,'CLAREIRA',.214);tx(-9.33,51.262,'POMAR',.26)
    tx(3.897,27.204,'PEDESTRES',.209,'a',ang=90);tx(8.63,26.382,'RAMPA',.223,'a',ang=90);tx(8.65,43.7,'ALAMEDA',.227,'a',ang=90)
    tx(14.68,40.14,'3 CIPRESTES',.209,ang=90);tx(18.67,51.98,'VISITAS',.208)
    tx(8.65,56.71,'PORTAL',.223)
    s.dim(53.82,60,16.68,25.6,True)
    tx(7.191,12.285,'12,00 × 17,50',.213,'a')
    notes=[('Chegada',['Portal recuado 6,18 m em relação à rua.','Três ciprestes à direita de quem entra.','Pedestres à esquerda, fora da alameda.']),('Pomar e lazer',['Clareira de 6,40 m de diâmetro.','Chafariz, banco de 2 m e árvore de sombra.','Gramado de brincar com traves removíveis.','Limite tracejado sem cerca física.']),('Fundos',['Tilápias ao lado das bananeiras, perto','do galinheiro, em tanque próprio.','O lago de banho permanece no escritório.','Verificar a implantação sanitária do conjunto.']),('Orientação',['Norte embaixo, em direção à rua.','Leste à esquerda e oeste à direita.','P1 e C1 indicam as reservas da ARQ 08.'])]
 else:
    s.circ(5.82,.87,.72,'b','dbeaf4')
    for key,pts in A['ramais'].items():
        col='b' if key=='B1' else ('h' if key=='calha' else 'g')
        s.path(pts,col)
        u,v=pts[-2];x,y=pts[-1];angle=math.atan2(y-v,x-u)
        s.path([(x-.76*cos(angle-.56),y-.76*sin(angle-.56)),(x,y),(x-.76*cos(angle+.56),y-.76*sin(angle+.56))],col)
    tx(10.88,1.02,'TORRE',.213,'b');tx(5.635,8.32,'B1',.185,'b');s.circ(-4.47,11.71,.32,'g',white);tx(-7.52,11.66,'B2H',.201,'g')
    tx(-8.65,13.6,'P1',.231,'b');tx(-2.365,13,'C1',.199,'g');tx(-5.234,7.513,'B2',.191,'g')
    tx(7.37,-15.04,'B2  /  REPOSIÇÃO',.21,'g');tx(1.947,20.57,'CALHA',.209,'h')
    tx(-6.88,26.221,'P1   /   POTÁVEL',.252,'b');tx(-6.88,28.139,'5.000 L + 1.000 L',.223,'b')
    tx(-6.88,33.844,'C1   /   CHUVA',.252,'g');tx(-6.88,35.697,'20.000 L',.223,'g')
    s.path([(x,y) for x,y,z in HS['rota']],'hb',dash=True)
    s.path([(x,y) for x,y,z in P['central']['percursos']['B2']],'g')
    s.line(.14,7.48,8.52,5.51,'qa');tx(11.33,5.51,'CENTRAL   /   37',.214,'qa')
    s.line(4.99,-.75,1.75,-2.92,'hb');tx(.83,-3.68,'H17',.21,'hb')
    notes=[('Azul   /   Água potável',['P1 · reserva inferior proposta de 5.000 L.','B1 · recalque para a caixa de 1.000 L.','B4 · serviço na torre. Ver detalhe 24.','O boiler de 500 L é de água quente.']),('Verde   /   Água de chuva',['C1 · cisterna proposta de 20.000 L.','Ocre · coleta e tratamento a definir.','B2 · saídas separadas para reposição','do lago e das tilápias, sujeitas à análise','da água para cada finalidade.','B2H · espera fechada para a horta.']),('Premissa do memorial',['210 m² × 100 mm × 0,80 = 16.800 L.','A chuva captada varia com o clima, a área','conectada e as perdas de coleta.']),('Diagrama de intenção',['Sem conexão entre P1 e C1. Não interligar','o lago, o tanque e o sistema sanitário.','Validar qualidade da água, retorno, vazão,','desníveis, escavação e distâncias sanitárias.'])]
 if hyd:notes[2]=('Quando C1 enche',['E1 conduz a sobra até o jardim JC1.','A grelha S1 marca o limite de acumulação.','S2 recebe a subida de nível e alimenta B3.','Esperas no lote. Ver ARQ 19 a 22.'])
 else:notes[1][1].append('JC1 · jardim entre o pomar e a Rua Norte.')
 s.dim(-22,38,-20,-23.136);s.dim(-20,60,38,42.231,True)
 s.write(notes)
net=json.loads((D/'redes.json').read_text())
def rotas(s,keys,local=False):
 for key,name,cat,pts in net['routes']:
    if key not in keys:continue
    q=[]
    for x,y,z in pts:
        if not q or (x,y)!=q[-1]:q.append((x,y))
    if local and name.startswith('G10'):q=q[:3]
    if local and name.startswith('G07'):q=q[:-2]
    if len(q)>1:s.path(q,'h'+cat)
    if local:
        s.circ(*q[0],.085 if cat=='n' else .063,'h'+cat,white)
    for (a,b),(c,d) in zip(q,q[1:]):
        r=math.hypot(c-a,d-b);u=s.u*.126
        if r<8*u:continue
        x=(a+c)/2;y=(b+d)/2;dx=(c-a)*u/r;dy=(d-b)*u/r
        s.path([(x-dx-dy*.53,y-dy+dx*.53),(x+dx,y+dy),(x-dx+dy*.53,y-dy-dx*.53)],'h'+cat,True,style['h'+cat][1])
 for key,name,x,y,z,cat in net['points']:
    if key not in keys or (local and (x < -5 or y>13 or y<0)):continue
    s.circ(x,y,.264,'h'+cat,white)
    if local:continue
    if name.startswith('CI'):
        xx,yy=(x+1.58,y-.72) if y>-1 else (x,y-1.13) if x<30 else (x+2.12,y)
        s.text(xx,yy,name,.245,'hn')
def rede11():
 s=Sheet('09-Esgoto','Redes enterradas','VASOS E ÁGUAS CINZAS    /    C + I',200,(10,-.2))
 s.box(-.15,11.85,-.15,17.35,'n',warm);s.box(-3.82,-.15,-.85,10.22,'n','f9f6ef')
 s.box(21,36,-5,15,'p',garden);s.box(26.5,30.5,-7,-4,'m',wood)
 s.box(-10.87,-4.36,-.55,11.38,'p',garden);s.path(G['lago'],'v',True,water)
 s.box(*P['tanque'],'l',water);s.box(*P['TEvap']['limites'],'p','dbe6cb')
 for x,y,t in [(-12.7,16,'CB 1'),(16.5,15,'CB 2'),(-10.92,-3.21,'CB 3')]:
    s.circ(x,y,1.764,'p','e2ebd6');s.text(x,y+2.54,t,.275,'hg' if t!='CB 3' else 'a')
 for x,y,t in [(5.82,13.79,'CASA'),(28.5,-5.43,'GALINHEIRO'),(24.05,-13.8,'TILÁPIAS'),(28.2,4.21,'PIQUETES'),(-3.13,-4.24,'LAGO'),(-7.342,5.34,'HORTA'),(31.2,-14,'TEvap')]:s.text(x,y,t,.25)
 rotas(s,'NEFICG')
 net22(s,False)
 s.text(-1.039,11.795,'CGD',.242,'hg');s.text(5.814,14.78,'ramais na folha 12',.201,'a')
 s.dim(26.3,30,-15.45,-16.74)
 s.text(10,-18.53,'VASOS   /   CI 01 A 05   /   TEvap',.292,'hn');s.text(10,-17.29,'BANHO E SERVIÇO   /   CB 1 E CB 2',.292,'hg')
 s.write([('Vasos sanitários',['EN e EC do subsolo na folha 40.','Ocre · rede exclusiva dos vasos.','O trecho externo passa por cinco caixas','de inspeção e entra na galeria do TEvap.','O corte está na folha 10.']),('Águas cinzas',['Verde · banho e lavatórios até o CB 2.','As pias passam pela caixa de gordura.','A lavanderia se junta depois, rumo ao CB 1.','CB 3 permanece sem alimentação proposta.']),('Separação',['Sem ligações ao lago, criação de peixes,','galinheiro ou reservatórios de água.','3,70 m entre bordas do TEvap e do tanque.','É uma medida da planta, sujeita a revisão.']),('Antes de locar',['Conferir afastamentos sanitários, declives,','solo, lençol freático, capacidade e destino','das águas cinzas com responsável técnico.'])])
def corte11():
 s=Sheet('10-TEvap','Fossa de evapotranspiração','TEvap    /    ESTUDO DE VOLUME',50,(4,.28))
 s.text(4,-4.56,'01    /    PLANTA DA BACIA',.31)
 s.box(0,8,-3.68,-1.28,'w','d7ddd9');s.box(.10,7.90,-3.58,-1.38,'p',garden)
 s.box(.112,7.888,-2.806,-2.154,'n',white,True)
 for j in range(34):
    x=.13+j*.221;s.line(x,-2.806,x,-2.154,'base')
 s.line(-1.433,-2.48,.631,-2.48,'hn');s.circ(-1.433,-2.48,.28,'hn',white);s.text(-1.433,-2.48,'05',.27,'hn')
 s.text(-.64,-2.76,'ENTRADA',.248,'hn');s.text(4,-2.48,'GALERIA CENTRAL',.24,'t')
 s.dim(0,8,-3.68,-4.047);s.dim(-3.68,-1.28,8,8.55,True)
 s.text(4,-.35,'02    /    CORTE LONGITUDINAL',.31)
 s.box(0,8,1.263,3.0,'w','d3d9d6')
 s.box(.1,7.9,1.346,2.866,'w','384741')
 for a,b,c,n0 in [(1.35,1.75,'e0c4a6','Solo vegetal'),(1.75,2.05,'f2dfbf','Areia'),(2.05,2.35,'c9cec6','Brita'),(2.35,2.85,'adb7b5','Recepção')]:
    s.box(.112,7.888,a,b,'m',c)
    s.dim(a,b,8,8.51,True);s.text(4,(a+b)/2,n0,.218,'t')
 for j in range(34):
    x=.126+j*.221;s.box(x,x+.192,2.374,2.85,'r',None)
 s.text(4,2.6,'Galeria em arco e material drenante',.22)
 s.line(-2.26,1.35,-.02,1.35,'p');s.line(8,1.35,8.26,1.35,'p')
 s.text(-1.38,1.13,'Terreno  −0,15',.229)
 s.line(-1.433,2.463,.631,2.513,'hn');s.text(-.925,2.178,'Eixo final  −1,313',.226,'hn')
 s.dim(1.35,2.85,8.71,9.17,True)
 s.line(5.38,2.867,5.38,3.42,'w');s.text(5.38,3.578,'Fundo impermeabilizado  −1,65',.236)
 s.text(4,4.606,'COORDENADAS VERTICAIS REFERIDAS AO TÉRREO   ±0,00',.217,'a')
 s.write([('Forma proposta',['Bacia externa de 8,00 × 2,40 m.','O leito tem 1,50 m abaixo do terreno.','A base chega à cota −1,784 m.','A seção representa o eixo da galeria.']),('Camadas do modelo',['0,40 m de solo com bananeiras.','0,30 m de areia sobre 0,30 m de brita.','0,50 m de recepção com galeria em arco.','Espessuras ilustrativas.']),('Entrada',['Somente esgoto dos vasos sanitários.','O ramal N05 vem da CI 05.','A câmara fica sob o material filtrante.','Ver cenas 17 e 22 no Blender.']),('Estudo preliminar',['Validar população, clima, solo, estanqueidade,','inspeção e solução para sobrecarga.','Conferir o local antes de definir a tecnologia.'])])

# O eixo X aumenta para oeste na implantação. Da fachada sul o observador vê o oeste à esquerda.
class ElevationSul(Sheet):
 def path(s,ps,*a,**kw):return super().path([(2*s.centre[0]-x,y) for x,y in ps],*a,**kw)
 def text(s,x,y,*a,**kw):return super().text(2*s.centre[0]-x,y,*a,**kw)
 def circ(s,x,y,*a,**kw):return super().circ(2*s.centre[0]-x,y,*a,**kw)
def acesso11():
 s=ElevationSul('11-Acesso','Acesso à caixa superior','FUNDOS    /    TORRE TÉCNICA',50,(7.56,-4.79))
 s.box(3.5,10.42,-7.451,.15,'n',warm);s.box(4.05,7.60,-9.85,-7.59,'r',wood)
 s.box(3.91,7.74,-9.965,-9.85,'w','566965');s.box(6.35,7.38,-9.664,-7.59,'d',white)
 for i in range(10):s.line(6.524,-9.131-i*.035,7.212,-9.131-i*.035,'r')
 s.circ(6.51,-8.59,.041,'d');s.line(2.34,.15,10.48,.15,'p')
 s.box(4.605,10.105,-7.59,-7.45,'r','536859')
 for x in [4.63,5.2,5.82,6.54,7.5,8.37,9.25,10.07]:s.line(x,-8.714,x,-7.59,'w')
 s.line(4.63,-8.714,10.07,-8.714,'w')
 for j in range(56):
    x=4.67+j*.097
    if x<5.195 or x>5.82:s.line(x,-8.714,x,-7.59,'r')
 for x in [5.22,5.80]:
    s.line(x,-7.59,x,-2.326,'w');s.line(x,-2.326,x,.15,'d',True)
 for j in range(19):s.line(5.22,-2.37-.29*j,5.80,-2.37-.29*j,'w')
 for j in range(8):s.line(5.22,-.05-.29*j,5.80,-.05-.29*j,'d')
 s.box(5.158,5.862,-4.165,-2.321,'w','3f605c');s.box(5.326,5.69,-3.82,-3.72,'d','ce8c41')
 s.dim(-7.59,.15,3.5,1.565,True);s.dim(-2.37,.15,5.14,2.738,True)
 for z,t in [(-7.15,'Piso a +7,59'),(-5.74,'Escada fixa'),(-3.17,'Painel com chave'),(-1.251,'Trecho removível')]:
    s.line(5.903,z,6.57,z,'a');s.text(7.366,z,t,.209,'a')
 s.text(5.81,.546,'ELEVAÇÃO   /   FUNDOS',.244)
 s.dim(4.605,10.105,-8.73,-10.171,lab='5,50 m   /   PATAMAR')
 s.box(8.98,9.88,-8.66,-7.606,'po',None)
 s.circ(4.99,-8.49,.082,'hb','bbdcf3')
 s.text(9.422,-8.098,'SAÍDA',.204,'po')
 s.line(10.11,-8.17,11.46,-8.17,'po');s.text(12.414,-8.17,'VER 23',.239,'a')
 s.text(11.63,-4.263,'BASE DA ESCADA',.237)
 s.box(10.047,13.22,-3.783,-3.27,'n',warm);s.text(11.63,-3.531,'GRELHA DO POÇO INGLÊS',.202)
 s.box(10.974,12.279,-3.162,-1.408,'r',wet);s.line(11.33,-2.45,11.92,-2.45,'w')
 for x in [11.33,11.92]:s.circ(x,-2.45,.065,'w')
 s.text(11.63,-1.06,'MÓDULO SOBRE BASE PRÓPRIA',.206,'a')
 s.write([('Uso normal',['Primeiro degrau fixo a 2,52 m do terreno.','Painel liso com chave na parte baixa.','O trecho inferior fica guardado.','Ver cenas 15 e 16.']),('Acesso de serviço',['O trecho ocre representa o módulo removível.','O encaixe e a base ficam fora da grelha.','O patamar tem guarda-corpo e portinhola.','Porta para dentro e portão para o telhado.']),('Torre',['O patamar fica 7,74 m acima do terreno.','Caixa de 1.000 L sobre boiler de 500 L.','Examinar as cenas 20 e 21 em corte.']),('Revisão obrigatória',['Comparar meios de acesso, fixação, resgate,','espaço de manutenção e proteção de queda.','Estudar como retirar a tampa e o reservatório.','A proposta ainda requer projeto técnico.'])])
def interno11(alt):
 single=alt==2;alt=alt==1;lab='B + I' if single else 'A + D' if alt else 'C + I'
 s=Sheet('16-Ramais-BI' if single else '13-Ramais-AD' if alt else '12-Ramais-CI','Ramais da casa','SOBREPOSIÇÃO DE PAVIMENTOS    /    '+lab,100,(5.17,7.817))
 for bb in [(-.15,11.85,-.15,17.35),(0,4.5,0,1.8),(7.1,11.7,7.90,10.05),(0,4.5,5.35,10.05),(4.65,6.95,0,3.40),(-3.85,-.15,-.95,10.2)]:s.box(*bb,'n',warm)
 s.box(0,4.5,0,3.6,'v',None,True);s.box(7.1,8.75,6.05,7.6,'v',None,True)
 if not alt:s.box(.10,1.45,.25,2.15,'l',None,True)
 if not single:s.line(9.375,7.9,9.375,10.05,'n')
 rotas(s,'NGCSV'+('AD' if alt else 'BI' if single else 'FI'),True)
 for x,y,txt in [(5.804,1.63,'ESCADA'),(2.33,7.48,'COZINHA'),(2.164,10.75,'TÉRREO'),(9.42,10.71,'BANHOS '+lab[0]),(2.18,-.87,'SUÍTE '+lab[-1]+'   /   SUÍTE 1'),(8.343,5.822,'LAVABO'),(-2.216,5.916,'GOURMET'),(6.55,13.457,'ESPERA DO SUBSOLO'),(-2.575,10.38,'CGD'),(-5.215,12.338,'CG 03'),(14.289,7.713,'CI 01'),(14.43,9.59,'CG 01')]:s.text(x,y,txt,.263)
 s.line(-4.92,11.79,-6.611,11.79,'hg');s.text(-7.281,11.79,'CB 1',.265,'hg')
 s.line(13.858,8.91,13.858,12.252,'hg');s.text(13.867,12.69,'CB 2',.265,'hg')
 s.line(13.802,8.317,13.802,.01,'hn');s.text(13.802,-.45,'TEvap',.265,'hn')
 for k,(cat,title) in enumerate([('hn','VASOS'),('hg','CINZAS'),('hv','VENTILAÇÃO'),('hs','ESPERA')]):
    x=-5.09+5.69*k;s.line(x,18.603,x+.872,18.603,cat);s.text(x+2.38,18.603,title,.24,cat)
 s.write([('Ramais   /   '+lab,(['Dois sanitários sociais independentes.','Suíte com box duplo e ralo comum.','Compare as folhas 06 e 07 e a cena 23.'] if alt else ['Social único com um lavatório.','Suíte com banho de casal e uma ducha.','Ver folhas 15 e 04 e cena 26.'] if single else ['Social 1 e banho privativo da suíte 2.','Suíte com banho de casal e uma ducha.','Compare as folhas 03 e 04 e a cena 19.'])),('Leitura',['Plantas de vários níveis sobrepostas.','Os cruzamentos podem ter alturas distintas.','No Blender, isole os grupos HS no Outliner.','Ver a continuação externa na folha 09.']),('Destinos',['Vasos seguem até a CI 01 e o TEvap.','CGD identifica a caixa de gordura.','CB 1 e CB 2 são círculos de bananeiras.','O subsolo tem espera sem destino definido.']),('A compatibilizar',['Dimensionar vazões, diâmetros, declividades,','desconectores, acessos e ventilação.','Resolver travessias da estrutura e recalque.'])])

def banho11():
 s=Sheet('14-Banho-Casal','Banho da suíte   /   dois lugares','MEZANINO    /    OPÇÃO I',25,(2.25,1.76));w=s.wall;box=s.box
 box(0,4.5,0,3.60,'base','f8f8f3')
 w('y',-.075,-.15,3.75,[(.30,2.60,'v')]);w('y',4.575,-.15,3.75)
 w('x',-.075,0,4.50,[(3.55,4.35,'v')]);w('x',3.675,0,4.50,[(3.6,4.4,'s')])
 w('y',3.275,.014,1.75);w('x',1.675,3.35,4.485,[(3.5,4.3,'p+')]);wc(s,3.925,.033);exhaust(s,2)
 box(.30,3.20,3.031,3.591,'l',white)
 for q in (1,2.5):basin(s,q,3.311)
 x,X,y,Y=P['suite']['banheira']
 def curve(q):return math.copysign(abs(q)**.472,q)
 for rx,ry,fill in [((X-x)/2,(Y-y)/2,white),(.59,.87,wet)]:
    s.path([(.775+rx*curve(cos(i*pi/48)),1.2+ry*curve(sin(i*pi/48))) for i in range(96)],'l',True,fill)
 for q in (.483,1.067):
    box(q-.24,q+.24,.43,.76,'l',white);box(q-.207,q+.207,.34,.516,'l','64867a')
    for dx in (-.064,.064):s.circ(q+dx,2.069,.031,'d',wood)
 s.circ(.775,1.554,.055,'l',white);s.circ(.061,1.27,.028,'d');s.line(.061,1.27,.342,1.27,'d')
 box(*P['suite']['box'],'l','d6e7e3');s.line(2.50,1.556,3.19,1.556,'v');s.line(2.61,.07,2.61,.299,'l');s.circ(2.61,.299,.107,'l')
 box(2.319,3.131,1.2,1.252,'r',white)
 s.text(2.54,.68,'DUCHA',.30);s.text(.775,1.08,'DOIS LUGARES',.29);s.text(.775,1.215,'1,90 × 1,35 m',.255)
 s.text(-.314,1.428,'JANELA   /   POMAR',.276,'v',True,90);s.text(1.99,1.827,'ABERTO',.237,'a')
 s.dim(1.45,2.5,1.556,1.687);s.dim(.25,2.15,-.449,-.66,True);s.dim(.10,1.45,-.19,-.368)
 s.dim(1.70,3.2,-.19,-.368);s.dim(0,3.2,-.493,-.707);s.dim(3.35,4.5,-.201,-.707)
 s.dim(0,3.6,4.67,5.077,True);s.dim(0,4.50,3.77,4.13)
 s.dim(2.15,3.031,1.45,1.84,True,'0,881');s.dim(.015,1.565,1.70,1.578,True)
 s.text(1.754,3.349,'BANCADA DUPLA',.255);s.text(3.989,3.252,'CLOSET',.262,'a')
 s.line(3.989,3.314,3.989,3.712,'a');s.path([(3.94,3.61),(3.989,3.712),(4.04,3.61)],'a')
 s.write([('Casal lado a lado',['Duas costas inclinadas e dois apoios de nuca.','A banheira ocupa 1,90 × 1,35 m.','A bica fica junto à janela, fora da passagem.','Duas cubas, uma ducha, vaso com porta e EX2.']),('Folgas do estudo',['1,05 m entre a banheira e o vidro lateral.','0,881 m da borda até a bancada.','Ducha aberta de 1,50 × 1,55 m.','Comparar com a alternativa D na folha 07.']),('Montagem',['O casco de 1,35 m excede o vão de 0,80 m','na posição de uso. Estudar giro e entrega','antes de fechar os vãos. Reservar acesso','para sifão, motor e manutenção.']),('Antes de comprar',['Confirmar assentos e volume útil no catálogo.','Calcular laje, carga cheia e dois ocupantes.','Rever água quente, drenagem, instalações','elétricas, impermeabilização e vidro.'])])


def exhaust(s,n):
 way=P['exaustao']['EX'+str(n)]
 x,y,z=way[0];X,Y,Z=way[-1]
 s.line(x,y,X,Y,'ex',True);s.box(x-.159,x+.159,y-.159,y+.159,'ex',white if n==1 else None,n==2)
 for i in (range(-2,3) if n==1 else []):s.line(x-.134,y+i*.049,x+.134,y+i*.049,'ex')
 if n==1:s.text(x-.49,y,'EX1',.164,'ex')
 else:s.text(x+.356,y,'EX2',.162,'ex')
def q3():
 c=True
 s=Sheet('17-Suite-2','Suíte 2 e Social 1','TÉRREO    /    PROPOSTA C',30,(9.384,7.437))
 w=s.wall;tx=s.text;box=s.box
 box(7.1,11.7,4.45,7.75,'base','faf7ef');box(7.1,11.7,7.9,10.05,'base',wet)
 w('x',4.375,7.1,11.70);w('y',7.025,4.30,10.2,[(4.6,5.4,'p+')]);w('y',11.775,4.3,10.2,[(5.75,7.05,'v'),(8.4,9.4,'v')])
 w('x',5.56,7.1,8.58,th=.12);w('y',8.64,5.56,7.75,[(5.754,6.674,'s')],.12)
 shelf(s,7.1,7.65,5.635,7.675,f=white);tx(8.1,6.72,'CLOSET',.23,ang=90)
 bed(s,9.78,11.68,4.55,5.45,1);tx(10.53,5,'0,90 × 1,90 m',.239)
 box(11.1485,11.6515,5.819,7.369,'m',wood);box(10.76,11.18,6.384,6.83,'m',white);s.line(10.817,6.41,10.817,6.81)
 tx(11.4,6.589,'MESA',.224,ang=90);tx(9.602,6.183,'SUÍTE 2',.355)
 w('x',7.825,7.1,11.7,[(9.57,10.49,'s')]);w('y',9.375,7.90,10.05);w('x',10.125,6.95,11.70,[(8.32,9.19,'s')])
 wc(s,8.75,7.924);box(9.858,10.242,9.83,10.022,'l',white);s.oval(10.05,9.618,.367,.514);s.oval(10.05,9.614,.26,.34)
 box(10.49,11.456,7.68,7.726,'d',wood);box(7.404,8.32,10.224,10.27,'d',wood)
 for x in (7.41,11.385):box(x-.26,x+.26,9.14,9.70,'l',white);basin(s,x,9.42)
 for x,sg in [(7.18,1),(11.62,-1)]:spray(s,x,8.41,x+.229*sg);s.line(x+sg*(1.025 if c else .858),7.939,x+sg*(1.025 if c else .858),8.881,'v')
 exhaust(s,1)
 tx(8.318,9.111,'SOCIAL 1',.294);tx(10.477,9.074,'BANHO PRIVATIVO',.289)
 tx(8.757,10.623,'SALÃO',.259,'a')
 s.dim(9.57,10.49,7.75,7.357);s.dim(8.32,9.19,10.2,10.438)
 s.dim(7.1,9.30,10.2,10.812);s.dim(9.45,11.7,10.2,10.812)
 s.dim(4.45,7.75,7.0,6.653,True);s.dim(7.90,10.05,7.0,6.653,True)
 s.dim(7.10,11.70,4.3,4.04)
 s.write([('Uso independente',['A suíte 2 tem acesso privativo ao banho.','A parede do salão fecha o antigo acesso.','Uma cuba e ducha de 1,10 × 1,155 m cada.']),('Social 1',['Entrada pelo salão. A grelha EX1 fica','no teto. O duto passa sobre os dois','banheiros até a parede exterior.','Compatibilizar com estrutura e esquadrias.']),('Mobiliário',['Cama de solteiro com 0,90 × 1,90 m.','A mesa fica sob a janela do quarto.','Closet aberto, rebocado e pintado de branco.']),('Referências',['As cotas indicam os vãos na alvenaria.','Conferir as passagens após os acabamentos.','Ver folhas 03 e 12 e fotos 28, 29, 39 e 45.'])])


E=A['excesso']
J=E['JC1'];ctg=E['contingencia'];Q=ctg['B3']
def seta(s,a,b,k,f=.5):
 x,y=a[:2];u,v=b[:2];ang=math.atan2(v-y,u-x)
 x+=(u-x)*f;y+=(v-y)*f;d=.30*s.u
 s.path([(x-d*cos(ang-.55),y-d*sin(ang-.55)),(x,y),(x-d*cos(ang+.55),y-d*sin(ang+.55))],k)
def jardim(s,hyd,detail=False):
 x,y=J['centro']
 for r,k,f in [(J['raios_borda'],'jc','e2edd8'),([v+.57 for v in J['raios_fundo']],'l','d8eded'),(J['raios_fundo'],'n','f4eee0')]:
    s.oval(x,y,r[0]*2,r[1]*2,k,f)
 a,b,c,d=P['pomar']['cerca']
 s.path([(a,d),(a,c),(b,c),(b,56.8)],'n',dash=True)
 s.line(b,58.25,b,d,'n',True);s.line(b,56.8,b,58.25,'po')

 if hyd:
    for name,k in [('E1','ov'),('S1','so'),('S2','rm'),('PG','so'),('RM','rm')]:
        pts=E.get(name,ctg.get(name))
        if detail and name=='E1':pts=pts[-2:]
        s.path([p[:2] for p in pts],k)
        for p,q in zip(pts,pts[1:]):
            if detail or name=='E1':seta(s,p,q,k)
        for a,b,_ in pts[1:] if name=='E1' else pts:s.circ(a,b,.20 if detail else .26,k,white)
    s.circ(*ctg['RM'][0][:2],.605,'rm','eee7f6')
    if not detail:
        s.text(-19.24,27.5,'E1',.211,'ov')
        s.path(P['pomar']['irrigacao'],'g',dash=True)
        for a in [-15,-9,-3]:s.line(a,41.45,a,48.7,'g',True)
 if not detail:
    s.text(x,52.46,'JC1',.195,'jc')
def chuva():
 s=Sheet('19-Jardim-Chuva','Da cisterna à rua norte','IMPLANTAÇÃO    /    JARDIM E POMAR',250,(8,35))
 t=s.text
 s.box(-22,4,8.25,60,'n','fbfcf7');s.line(-22,60,4,60,'w')
 for n,x,y,*other in G['elementos']:
    if n.startswith('Pomar') and -22<x<0 and 12<y<59.8:
        s.circ(x,y,1.54,'p','e8eddc');s.circ(x,y,.123,'p','89965a')
 s.box(-11.2,-2.2,18.8,28.8,'p','f1f5e9',True)
 t(-6.7,23.43,'GRAMADO',.259,'jc');t(-6.7,24.81,'Brincar',.22,'jc')
 s.circ(-9,36,3.2,'z','f2e8d9');t(-9,36,'CLAREIRA',.202,'a')
 for name,k in [('P1','b'),('C1','g')]:
    x,y,r,L=A[name];s.circ(x,y,r,k,'e4eef5' if k=='b' else 'd8efe5');t(x,y,name,.238,k)
 s.circ(-12.7,16,1.764,'n','f1ebe3');t(-12.7,16,'CB1',.24,'a')
 s.box(-.15,4,8.25,17.35,'w',white);t(1.95,14,'CASA',.218)
 jardim(s,True)
 s.path(Q['rota'],'qa',dash=True);s.circ(4.5,8.95,.26,'qa','bc5036');t(3.4,10.42,'Q3 / M3',.214,'eq')
 t(-9.52,61.69,'RUA NORTE',.26,'a')
 t(-12.4,9.51,'CASA    /    FUNDOS',.274,'t')
 for x,y,n in [(-7.8,16.51,'CP1'),(-19.88,18.2,'B'),(-19.44,33,'C'),(-19.44,49,'D')]:t(x,y,n,.205,'ov')
 t(18.5,10.44,'C1     /     20.000 L',.395,'eq')
 t(18.5,12.14,'Duas funções para a água de chuva',.271,'a')
 for y,k,lab,lines in [(16.4,'ov','E1     /     EXCESSO',['52,14 m de percurso pela lateral','Queda de 24,5 cm até o jardim','CP1, B, C e D para inspeção']),(27.5,'g','B2P     /     POMAR',['Gotejo setorizado proposto','46,51 m após a derivação','Seis frutíferas no setor inicial']),(38.6,'qa','Q3     /     SUBSOLO',['Comando da bomba e proteção','C21 no QDE   •   foto 57','Ver folhas 25, 28 e 31']),(49.7,'qa','M3     /     EM Q3',['Chave de impulso   •   foto 53','Solicita um ciclo com retorno a AUTO','A partida depende das proteções'])]:
    s.line(6.41,y,10.53,y,k,k in ['qa','g']);t(21.41,y,lab,.293,k)
    for j,h in enumerate(lines):t(21.04,y+2.19+1.55*j,h,.243)
 s.write([('01   /   Gramado',['Área de jogo livre, sem painel ou bacia.','A chuva segue em E1 pela lateral.','Verificar raízes e caixas de inspeção.','A bomba B3 fica em poço fechado.']),('02   /   Água para o pomar',['Reservar filtro e setorização na linha B2P.','Avaliar pressão e vazão disponíveis em B2,','qualidade da água e usos permitidos.','O extravasor continua independente.']),('03   /   Controle',['M3 na tampa de Q3. Ver folha 37.','Caminhos elétricos e água separados.','Rever cruzamentos em corte, comando,','proteção e parada local para serviço.']),('04   /   Rua Norte',['G e R são esperas dentro do terreno.','Só conectar após projeto e autorização.','Ver cortes 20, 22 e detalhe 21.'])])
def perf():
 s=Sheet('20-Cortes-Chuva','Jardim   /   perfil e cotas','COTAS DE ESTUDO    •    METROS',60,(0,6.51));t=s.text
 t(-4.82,.47,'A    /    QUEDA DE E1 EM 52,14 m',.32,'ov')
 t(4.44,.47,'PERFIL ESQUEMÁTICO   /   VERTICAL AMPLIADA',.221,'a')
 s.line(-7.9,1.34,7.9,1.34,'n');t(.22,1.098,'TERRENO    −0,15',.196)
 last=None
 for i,(lab,(x,y,z)) in enumerate(zip(['C1','CP1','B','C','D','JC1'],E['E1'])):
    u=-7.35+.282*sum(math.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(E['E1'][:i],E['E1'][1:i+1]));v=2.29+4.45*(-z-.46)
    if last:s.line(*last,u,v,'ov')
    if i<5:s.box(u-.134,u+.134,1.34,v+.144,'n','f6f0df')
    s.circ(u,v,.072,'ov',white);t(u,v+.44,lab,.23,'ov');t(u,v+.77,('%.3f'%z).replace('.',','),.22)
    last=(u,v)
 s.line(-7.87,4.76,7.87,4.76,'n')
 t(-4.94,5.22,'B    /    CORTE DE JC1   •   1:60',.304,'jc')
 s.dim(-5.17,5.17,6.78,5.943,lab='10,34 m')
 s.path([(-7.8,6.8),(-5.17,6.8),(-2.65,7.64),(2.65,7.64),(5.17,6.8),(7.8,6.8)],'jc')
 s.path([(-3.22,7.45),(-2.65,7.64),(2.65,7.64),(3.22,7.45)],'l',True,water)
 s.line(-3.37,7.40,3.37,7.40,'rm',True)
 t(-6.44,6.52,'−0,15',.22);t(-4.59,7.72,'3H : 1V',.227,'jc');t(0,7.995,'LEITO    −0,99',.226,'jc')
 s.dim(-2.65,2.65,7.72,8.57,lab='5,30 m')
 t(-4.42,9.41,'C    /    SUBIDA DA ÁGUA NO LEITO',.302,'eq')
 for i,(n,k,h,c) in enumerate([('S1','so','19 cm','−0,80'),('S2','rm','24 cm','−0,75'),('ALARME','qa','30 cm','−0,69'),('BORDA','jc','84 cm','−0,15')]):
    x=-5.95+3.95*i;s.box(x-1.83,x+1.83,9.99,12.57,k,'f1f4ef');t(x,10.57,n,.25,k);t(x,11.31,h,.37);t(x,12.06,c,.242,'a')
 s.write([('Traçado de E1',['Perfil desenvolvido e ampliado na vertical.','Fundo do tubo de −0,46 a −0,705 m.','Queda média de 0,47%. Verificar vazão,','recobrimento, perdas e risco de retorno.']),('Leito e taludes',['Fundo com 5,30 × 2,60 m. Taludes 3H/1V.','A depressão total mede 84 cm.','A lâmina até S1 é de 19 cm. Cerca de','2.793 L brutos antes de pedras e plantas.']),('Cheia',['A entrada fica 9,5 cm acima de S1 e','4,5 cm acima de S2. Verificar remanso','com as grelhas submersas e prever rota','superficial segura para falha das saídas.']),('Limites',['Sondar o lençol e ensaiar a infiltração.','Ver estabilidade e afastamento do muro.','Evitar lâmina permanente. Se necessário,','reduzir a escavação e rever as cotas.'])])

def frente():
 s=Sheet('21-Rua-Norte','Jardim e acesso de serviço','RUA NORTE    /    DETALHE',80,(-9.49,53.85));t=s.text
 s.box(-20.38,1.4,45.51,60,'n','fbfcf6');s.line(-20.38,60,.65,60,'w');s.line(.65,60,1.4,59.1,'w')
 for x in [-15,-9,-3]:
    s.circ(x,48,1.27,'p','e1ecd3');s.circ(x,48,.102,'jc','70965a')
    s.line(x,45.51,x,48.7,'g',True)
 t(-11.92,46.22,'POMAR    /    GOTEJO B2P',.268,'g')
 jardim(s,True,True)
 s.line(-17.7,45.51,-17.7,49,'ov');s.circ(-17.7,49,.18,'ov',white)
 s.path([(-17.18,45.51),(-17.18,58.05),(-14.08,58.05)],'qa',dash=True)
 t(-19.09,48.11,'E1   /   D',.23,'ov')
 t(-17.62,54.24,'C21   /   Q3 NO SUBSOLO',.214,'qa',True,90)
 t(-11.6,51.21,'JC1    /    LEITO VEGETADO',.244,'jc')
 t(-14.38,52.48,'E1',.23,'ov');t(-10.72,54.91,'S1',.236,'so')
 t(-13.99,54.55,'S2',.231,'rm');t(-13.45,58.01,'B3',.236,'rm')
 t(-10.59,58.18,'CP2',.225,'so');t(-14.19,59.31,'R',.235,'rm');t(-10.94,59.36,'G',.235,'so')
 t(-10.26,56.48,'PG',.23,'so');t(-14.04,56.13,'S2   /   PB3',.194,'rm')
 t(-4.2,52.17,'GRAMADO',.248,'jc')
 t(-3.05,56.3,'ACESSO DE SERVIÇO',.241,'po')
 s.line(-5.99,57.55,-4.512,56.7,'po')
 t(-3,58.72,'PORTAL A OESTE   →',.227,'a')
 t(-9.48,61.32,'RUA NORTE    /    SEM LIGAÇÃO À VIA',.29,'a')
 s.dim(-16.77,-6.43,53.85,49.87,lab='10,34 m')
 s.write([('01   /   Borda do pomar',['Cerca com portão de serviço travado.','Acesso reservado a manutenção.','Controlar a erosão e conferir as raízes,','a fundação do muro e a área de manobra.']),('02   /   S1 e S2',['CP2 até G com 1,18 m e queda de 1%.','A linha RM segue 1,38 m do eixo do poço','até R. As esperas ficam 65 cm para dentro.','Conferir conexões, curvas e cotas reais.']),('03   /   Acesso',['O portão lateral serve à manutenção.','Manter o entorno livre para inspeção.','Chave M3 na tampa de Q3.','O painel Q3 fica no subsolo.']),('04   /   Condições',['G e R aguardam destino autorizado.','Proteger contra retorno e travar B3 se','o receptor não estiver disponível.','Ver Q3 e M3 nas folhas 25, 28 e 37.'])])


def bomba():
 s=Sheet('22-Bomba-B3','Bomba de emergência','CORTE LOCAL   /   COMANDO POR NÍVEL',15,(0,1.15))
 t=s.text
 # Z do terreno -0,15 m. Os dois ramos foram rebatidos para leitura.
 t(-1.26,-.375,'PB3    /    POÇO DE ÁGUA PLUVIAL',.286,'t')
 t(1.28,-.375,'ACESSO PELO POMAR',.248,'jc')
 t(0,-.146,'TAMPA COM TRAVA',.241)
 s.box(-2.01,-.67,.15,.224,'p',garden);s.box(.67,2,.15,.224,'p',garden)
 s.box(-.67,.67,.125,.185,'w','b3b4a9')
 for x in [-.58,.58]:s.circ(x,.151,.024,'n',white)
 for x in [-.67,.585]:s.box(x,x+.085,.185,2.10,'n','eae7dc')
 s.box(-.67,.67,2.10,2.21,'n','eae7dc')
 s.box(-.585,.585,1.13,2.098,'l','dceff0')
 s.path([(-1.81,.84),(-.558,.91),(-.558,1.06),(-1.81,.99)],'rm',True,'f2eefb')
 seta(s,(-1.75,.915),(-.70,.99),'rm')
 t(-1.347,.659,'S2   /   CHEGADA',.235,'rm')
 s.line(-1.86,.75,-1.86,.99,'n');s.line(-1.76,.75,-1.76,.84,'n')
 s.line(-1.92,.75,-1.70,.75,'w');t(-1.57,.473,'Grelha   −0,75',.225,'rm')
 for name,z,c in [('Alarme',.91,'qa'),('Liga',1.13,'rm'),('Desliga',1.47,'rm')]:
    s.line(-.39,z,.57,z,c,True);s.circ(-.394,z,.035,c,white);s.line(-.394,z,-.836,z+.26,c)
    s.line(-.836,z+.26,-1.26,z+.26,c)
    t(-1.53,z+.26,name+'   −'+fmt(z),.219,c)
 s.line(-.395,.32,-.395,1.6,'m')
 s.box(-.235,-.028,1.644,1.93,'w','72a9a2');s.box(-.30,.04,1.838,1.956,'w','518d8c')
 s.box(-.24,-.014,1.956,2.045,'m','dbdbca');t(-.131,1.75,'B3',.281,'t')
 for x in [-.26,-.034]:s.box(x,x+.048,2.043,2.1,'m','787d71')
 s.path([(.04,1.864),(.158,1.864),(.158,.599),(1.86,.599),(1.86,.662),(.222,.662),(.222,1.929),(.04,1.929)],'rm',True,'e3d9f5')
 seta(s,(.19,1.76),(.19,1.4),'rm');seta(s,(1,.63),(1.76,.63),'rm')
 for z,nm in [(.86,'Registro de isolamento'),(1.286,'Válvula de retenção')]:
    s.box(.107,.273,z-.08,z+.08,'rm','e5dcf5')
    s.line(.274,z,.856,z,'m');t(1.39,z,nm,.238,'t')
 s.path([(.13,1.33),(.25,1.33),(.19,1.23)],'rm',True,'9071b9')
 s.line(.27,.86,.39,.86,'qa');s.line(.39,.80,.39,.92,'qa')
 t(1.30,.46,'RM   /   RECALQUE',.255,'rm')
 t(1.24,1.63,'Saída exclusiva até R',.221,'rm')
 t(1.24,1.766,'Ver planta 21',.209,'a')
 s.dim(-.585,.585,2.21,2.354,lab='1,17 m   /   INTERNO')
 t(0,2.61,'Cotas relativas ao térreo    •    Tubos rebatidos no corte    •    Bomba e níveis para estudo',.212,'a')
 s.write([('01   /   Água alta',['S1 recebe primeiro, na cota −0,80 m.','S2 recebe a partir de −0,75 m e desvia','água para o poço PB3 fora do jardim.','As admissões são separadas.']),('02   /   Sensores no poço',['Liga em −1,13 m e para em −1,47 m.','Avisa nível alto em −0,91 m. A sonda','do jardim alerta à parte em −0,69 m.','Rever níveis, ciclos e submergência.']),('03   /   Q3 no subsolo',['M3 em Q3 solicita um ciclo.','A chave retorna ao modo automático.','Bloquear em falta de água, manutenção,','falha ou destino fechado. Alarme à parte.']),('04   /   Limites da proposta',['Dimensionar pela chuva local, vazão,','perdas, desnível e nível do receptor.','Intertravar o bombeamento sem destino','livre. B3 não elimina o risco de inundação.'])])

def patamar():
 s=Sheet('23-Passarela','Patamar e telhado','PLANTA     /     SAÍDA OESTE',25,(7.34,-.41))
 a=P['acesso'];x,X,y,Y=a['patamar'];g,G,_=a['portao']
 s.box(3.965,10.615,-.75,2.005,'n','f4f5f0')
 for i in range(32):s.line(4.1+.2*i,-.75,4.1+.2*i,2.005,'base')
 for xx,XX,yy,YY in a['modulos'][3:5]:
    e=min(XX,10.615);s.box(xx,e,yy,YY,'fv','d6e2e7')
    for i in range(1,6):
        u=xx+.18833*i
        if u<e:s.line(u,yy,u,YY,'fv')
    for i in range(1,13):s.line(xx,yy+i*.1697,e,yy+i*.1697,'fv')
 s.box(4.05,7.6,-.75,2.005,'r',wood);s.box(4.20,7.45,-.60,2.005,'n',white)
 s.box(6.35,7.38,-.75,-.595,'d',white)
 s.line(7.324,-.662,7.324,.267,'d');s.path([(7.324-.929*cos(i*pi/36),-.662+.929*sin(i*pi/36)) for i in range(19)],'d',dash=True)
 s.circ(5.82,.87,.606,'b',water);s.circ(5.82,.87,.521,'b')
 s.text(5.82,.87,'1.000 L',.31,'b',False);s.text(5.82,1.728,'TORRE   /   BOILER ABAIXO',.257)
 s.box(x,X,y,Y,'pt','e3efeb')
 for j in range(1,55):s.line(x+.1*j,y,x+.1*j,Y,'base')
 s.box(g,G,Y,2.005,'pt','b5ded0')
 for j in range(32):s.line(g,-.68+j*.084,G,-.68+j*.084,'base')
 for u,v,w,k in [(x,y,5.126,y),(5.895,y,X,y),(x,y,x,Y),(X,y,X,Y),(7.62,Y,g,Y),(G,Y,X,Y)]:s.line(u,v,w,k,'w')
 s.line(5.15,y,5.87,y,'po');s.box(5.21,5.81,-2.515,y,'w',wood)
 s.box(6.077,6.193,-.6,-.522,'eu','e9dcf1');s.circ(4.99,-.935,.065,'hb','bbdcf3')
 s.text(4.99,-1.153,'H17',.248,'hb');s.text(6.07,-.34,'E17',.203,'eu')

 s.text(5.51,-2.383,'ESCADA',.234)
 s.text(5.51,-1.99,'01',.294)
 s.text(6.88,-.381,'02   /   PORTA',.233)
 s.text(7.307,-1.877,'PATAMAR   +7,59 m',.295)
 s.box(g-.04,G+.034,Y-.15,Y-.098,'po','d17f36')
 s.box(g-1.036,g-.067,Y-.15,Y-.098,'po',None,True)
 s.text(8.401,-1.048,'RECOLHIMENTO',.213,'a')
 s.text(9.432,-1.062,'03   /   PORTÃO',.24,'po')
 s.path([(5.51,-1.87),(5.51,-1.44),(9.43,-1.44),(9.43,-1.23)],'pt')
 s.path([(6.87,-1.44),(6.87,-.86)],'pt')
 for u,v in [(6.87,-.873),(9.43,-1.235)]:s.path([(u-.05,v-.1),(u,v),(u+.05,v-.1)],'pt',True,'127363')
 s.line(9.43,-.59,9.43,.02,'pt');s.path([(9.38,-.08),(9.43,.02),(9.48,-.08)],'pt',True,'127363')
 s.dim(g,G,.11,.34,lab='0,90 m')
 s.text(9.43,.842,'PISO VAZADO',.238);s.text(9.43,1.067,'10°  /  NORTE',.235,'a')
 s.text(9.43,1.772,'SEGUE P/ T1',.23)
 s.text(8.365,.82,'FV 04',.279,'fv');s.text(10.268,.82,'FV 05',.253,'fv')
 s.dim(x,X,-2.56,-2.829,lab='5,50 m   /   EXTENSÃO TOTAL')
 s.dim(y,Y,x,4.288,True,lab='1,49 m')
 s.text(7.34,2.221,'Trecho de chegada    /    Para a cobertura completa, ver folha 05    /    Norte para baixo',.23,'a')
 s.write([('01   /   Chegada',['A escada técnica permanece no eixo original.','Portinhola na frente do patamar e guarda-corpo','nos lados expostos. A posição dos consoles','é indicativa. Ver elevação na folha 11.']),('02   /   Torre',['A porta abre para dentro. A extensão lateral','separa a circulação do acesso à caixa.','Cota do patamar em relação ao térreo.','Desnível até o terreno de 7,74 m.']),('03   /   Cobertura',['Portão de correr com trava. A linha tracejada','indica o recolhimento ao lado da torre.','Transição sem degrau no estudo. Confirmar','vão livre, soleira, drenagem e arremates.','Não usar o guarda-corpo como ancoragem.']),('04   /   Antes de executar',['Projetar apoios, proteção coletiva e resgate.','Prever proteção contínua desde a subida,','incluindo transição, laterais e fins de curso.','Planejar o içamento de peças separadamente.','Pontos H17 e E17 na folha 24.'])])

def quadros18(s):
 s.box(4.305,4.5,6.117,6.843,'eq','274941');s.text(3.84,6.48,'D1',.212,'eq')
 for l,k,n,y in P['central']['registros']:
    s.box(.015,.49,y-.264,y+.157,'g' if k=='B2' else 'b','dceceb');s.text(.837,y-.052,l,.188,'a')
 s.box(.03,.61,5.968,8.91,'n',None,True)

 for y,d,lab,k in [(7.48,.82,'QDG','eq'),(8.28,.45,'QDE','eg'),(8.95,.33,'Q3/M3','eu')]:
    s.box(4.305,4.5,y-d/2,y+d/2,k,'244e47')
    s.text(3.63 if lab=='Q3/M3' else 3.84,y,lab,.201,k)
def torre17():
 s=Sheet('24-Torre-Servico','Torre   /   água e tomada','CORTE EM PLANTA    •    +7,59 m',16,(5.82,-.22));t=s.text
 s.box(4.05,7.6,-.75,1.42,'base','faf6eb')
 for x in [4.05,7.45]:s.box(x,x+.15,-.75,1.43,'w','354840')
 s.box(4.2,6.35,-.75,-.6,'w','354840');s.box(7.38,7.45,-.75,-.6,'w','354840')
 s.box(4.605,7.6,-1.909,-.75,'n','ebf1ed')
 s.box(7.304,7.372,-.61,.318,'po',wood)
 s.path([(7.336-.928*cos(i*pi/40),-.61+.928*sin(i*pi/40)) for i in range(21)],'n',dash=True)
 s.box(4.72,6.84,.557,1.223,'h','d5e3e8');t(5.78,.88,'BOILER   /   500 L',.315)
 s.box(6.071,6.199,-.6,-.525,'eu','aa83bb');s.line(6.135,-.524,5.89,-.235,'eu');t(5.8,-.18,'E17    /    C17',.314,'eu');t(5.8,-.082,'1,20 m SOBRE O PISO',.223,'eu')
 t(5.05,.231,'INTERIOR   /   ABRIR A PORTA',.264,'eq')
 t(6.857,-.424,'PORTA',.24,'a')
 s.circ(4.99,-.94,.056,'hb','b7dcf3');s.box(4.968,5.012,-.915,-.75,'hb','94cade');t(4.99,-1.18,'H17    /    B4',.328,'hb');t(4.99,-1.29,'0,90 m SOBRE O PISO',.217,'hb')
 t(6.48,-1.245,'PATAMAR    /    SUL',.287)
 t(6.48,-1.11,'Somente a torneira na face externa',.265,'a')
 s.dim(4.99,6.135,-1.36,-1.646,lab='1,145 m    /    PROJEÇÃO')
 t(7.013,.94,'C27*',.246,'eb');t(7.013,1.026,'RESERVA',.194,'eb')
 s.write([('Dentro da torre',['E17, tomada com tampa na face interna,','ao lado do batente. A chave externa saiu.','C17 exclusivo com PE e DDR até 30 mA','no QDG. Definir comando e seccionamento','seguro, tensão, plugue e grau IP em uso.']),('Fora da torre',['H17 alimentado por B4 na reserva P1.','10 L/min a 2 bar no engate, como meta.','Via RG4 na central do subsolo. Recalcular','perdas da rota de 49,07 m. Conferir a','curva, o refluxo e o nível mínimo.']),('Revisar em obra',['A medida entre eixos é só uma projeção.','Verificar umidade, manutenção, suporte','do tanque e abertura da porta. Não passar','cabos sob a folha nem pela rota de fuga.','Evitar respingos e conectores no piso.']),('Manutenção',['Ver vistas F56 e S33. Priorizar limpeza','a partir do solo e respeitar o manual dos','módulos. Evitar lava-jato sobre placas,','conectores, caixas e componentes elétricos.'])])
def num18(v,d=1):
 return ('%.*f'%(d,v)).replace('.',',') if v is not None else '—'
def row18(s,y,cells,xs,fill=None,ty='t',size=.255,left=.12,right=27.9,hh=.431):
 if fill:s.box(left,right,y-hh,y+hh,'base',fill)
 for x,c in zip(xs,cells):s.text(x,y,str(c),size,ty,False)
def el18(n,title,sub):
 return Sheet(n,title,sub,100,(14,11))
def ar18():
 s=el18('32-Climatizacao','Climatização   /   cinco ambientes','TÉRREO E MEZANINO    •    C31');t=s.text
 for j,base in enumerate([ground('C',True),upper('I',True)]):
    a=.41+j*14.07;v=.889
    def pt(x,y):return (a+x*v,1.1+y*v)
    for key,ty,vs,closed,fill,dash in base.vec:
        if ty=='path' and key in ('w','v','d') and max(y for x,y in vs)<10.24 and min(x for x,y in vs)>-.22:
            s.path([pt(x,y) for x,y in vs],key,closed,'aabcb5' if key=='w' and fill else None,dash)
    t(a+5,.238,'TÉRREO' if j==0 else 'MEZANINO    /    PRUMADA OESTE',.33,'eq')
    for i,r in enumerate(EL['clima']['salas']):
        if (i<3)==bool(j):continue
        x,y,z=r['pos'];X,Y=pt(x,y)
        s.path([pt(u,w) for u,w,_ in r['rota'][1:]],'et',dash=True)
        s.box(X-.49,X+.49,Y-.128,Y+.128,'eu','91699e')
        t(X,Y+(.52 if i==2 else -.52),'EV '+str(i+1),.251,'eu')
    x,y=pt(13.65,2.2);s.box(x-.28,x+.28,y-.49,y+.49,'eq' if j==0 else 'n',None,True)
    t(x,y+.9,'UE' if not j else 'DESCE',.265)
    s.line(x,y,*pt(12.19,2.2),'et')
 t(14,10.96,'RAMAL DE FLUIDO   /   PROJEÇÃO DE ESTUDO     •     DRENOS, INTERLIGAÇÕES E SUPORTES A COMPATIBILIZAR',.253,'a')
 xs=[1,4.44,8.07,10.7,13.05,15.52,18.51,21.58,24.5,26.67]
 row18(s,12.41,['EV','AMBIENTE','m²','FATOR/m²','PESS.','ELETR.','BTU/h','SOL FORTE','EV BTU/h','m*'],xs,'d4e6de')
 for i,r in enumerate(EL['clima']['salas']):
    row18(s,13.478+i*1.033,[i+1,r['nome'],num18(r['area'],3),r['solar'],r['pessoas'],r['eletronicos'],r['btuh'],r['forte'],r['ev'],num18(r['m'],2)],xs,white if i%2 else 'f2f2eb',size=.279)
 t(14,19.089,'PREVISÃO   /   61.948 BTU/h       •       SOMA DAS EVAPORADORAS   /   69.000       •       UNIDADE EXTERNA   /   47.800 NOMINAIS',.307,'ef')
 t(14,20.236,'* Ramais esquemáticos. A suíte master fica perto de 25 m. Confirmar percurso real antes de contratar.',.268)
 s.write([('Hipóteses',['Salas fechadas. Excluídos banhos e closets.','600 BTU/h por m² à sombra. 700 no oeste','com proteção parcial e 800 no teste solar.','Somar 600 por ocupante após o primeiro e','por eletrônico de uso frequente.']),('Uma unidade externa',['A condensadora fica na lateral oeste.','Cada ambiente tem controle local, linhas','isoladas de refrigerante, comunicação e','dreno. Não há duto comum de ar.']),('Limite simultâneo',['Os quartos pedem cerca de 40 mil BTU/h.','Uma referência de 47.800 BTU/h atende','a esse valor bruto. Com vídeo, faltariam','14.148 BTU/h na condição nominal.','Checar combinação, ruído, calor e perdas.']),('Opção para orçamento',['Orçar também dois sistemas, um para os','quartos e outro para o vídeo. Se o uso for','simultâneo, rever a capacidade. O salão de','pé-direito duplo exige cálculo separado.'])])
def cargas18():
 s=el18('33-Cargas','Cargas por circuito','BASE 220 V    •    SIMULAÇÃO');t=s.text
 for j in range(2):
    a=j*14.08;xs=[a+x for x in [.93,2.48,4.14,5.96,7.45,8.84,10.39,11.77,13.01]]
    def row(y,cells,fill,ty='eq'):row18(s,y,cells,xs,fill,ty,.245,a+.06,a+13.8,.467)
    row(.59,['ID','QD','VA','A','m','DJ*','mm²*','%','PAR'],'d1e4da')
    for i,c in enumerate(circs[18*j:18*j+18]):
        row(1.64+i*.997,[c['id'],c['quadro'][-1],c['va'] or '—',num18(c['amp'],2),c['m'],c['teste'] or '—',str(c['mm'] or '—').replace('.',','),num18(c['dv'],2),c['par'] if not c['reserva'] else '—'],'f7e6d5' if c['reserva'] else 'f0f4f0' if i%2==0 else white)
 t(14,19.97,'G   /   GERAL        E   /   ESSENCIAIS        OCRE   /   RESERVA FORA DA SOMA        %   /   QUEDA RESISTIVA NO TRECHO',.255,'eq')
 t(14,20.972,'* Simulação comparativa. Não emitir pedido de material. Rever todos os trechos, inclusive retorno do QDE na folha 35.',.252,'ef')
 s.write([('Leitura',['Cruzar com a lista da folha 30. Potências e','distâncias de ida são hipóteses. Todos os','usos em 220 V neste estudo. Em 220/127 V','usar o par indicado como hipótese. Para','380/220 V, simular a primeira fase e N.']),('Cálculo preliminar',['Cobre PVC, método B1 com dois condutores','carregados, 30 °C e fator de estudo 0,80.','DJ* é corrente de teste, sem curva definida.','Comparar Ib, In e Iz corrigida. Rever Icc,','aterramento, PE, neutro e seletividade.']),('Queda de tensão',['Resistividade de estudo 0,0225 ohm mm²/m.','Rever distribuição das cargas, temperatura,','motores, fatores de potência, agrupamento,','reatância e queda acumulada desde a rua.','Trechos enterrados exigem novo cálculo.']),('Exceções',['C31 usa a máxima corrente de resfriamento.','C34 inclui passagem para o QDE e não se','soma de novo. Somar recarga se simultânea.','Ver limites do inversor, DR e partida da B3.'])])

def demanda18():
 s=el18('34-Demanda','Demanda e entrada','ANÁLISE DE CENÁRIOS');t=s.text
 t(4.456,.39,'01    /    POTÊNCIA APARENTE',.329,'a')
 for i,c in enumerate(EL['cenarios']):
    y=1.67+i*1.232;t(3.22,y,c['nome'],.295,'eq')
    s.box(6.6,26.42,y-.26,y+.26,'base','ecede7')
    s.box(6.6,6.6+19.82*c['va']/40704,y-.25,y+.25,'eq','32584d' if i!=4 else '93704e')
    t(27.17,y,num18(c['va']/1000,2),.25,'eq')
 t(21.78,7.74,'kVA    /    SEM ABATER GERAÇÃO SOLAR',.263,'a')
 t(4.456,9,'02    /    CORRENTES DE LINHA',.329,'a')
 xs=[3.427,8.1,11,13.9,17.41,20.21,23.13,26.21]
 row18(s,10.34,['CENÁRIO','A  /  220','B  /  220','C  /  220','A  /  380','B  /  380','C  /  380','1F 220'],xs,'d8e5e0')
 for i,c in enumerate(EL['cenarios']):row18(s,11.43+1.07*i,[c['nome']]+[num18(z) for z in c['i220']+c['i380']+[c['monofasica']]],xs,'f2f3ed' if not i%2 else white,size=.283)
 t(14,17.539,'220    /    PARES AB, BC, CA        •        380    /    FASE E NEUTRO        •        1F    /    COMPARATIVO ARITMÉTICO',.289)
 t(14,19.218,'Cargas das reservas com valor atribuído somam 14 kVA adicionais. Salão sem equipamento definido.',.291,'ef')
 t(14,20.415,'Fazer o cálculo de demanda da distribuidora e analisar a exportação FV antes de escolher o padrão de entrada.',.277)
 s.write([('Cenários de uso',['Correntes em A com fator de potência','unitário para agregar as cargas. O pico','real depende de uso, motores, recarga e','placas de dados. Ver frações no CSV.']),('Noite e chuva',['Noite com o multi em 65% da máxima','corrente de frio. Na chuva, considerar B3','ligada e ar desligado. A manutenção','acrescenta H17 e E17 ao cenário noturno.']),('Casa ocupada',['Climatização em carga alta, cozinha, luz,','lavadora e recalque. Avaliar demanda','com e sem recarga do banco. Restringir','recarga no pico pode aliviar a entrada.']),('Antes de contratar',['A referência é residencial de baixa tensão.','Conferir tensão no local, extensão do ramal,','disponibilidade, limite de geração e regras','da distribuidora. A coluna 1F não significa','que a ligação esteja disponível.'])])
def banco18():
 s=el18('35-Banco','Reserva   /   cargas essenciais','QDE   •   DIAGRAMA FUNCIONAL');t=s.text
 def box(x,y,w,lab,desc,k='eq',fill='e6eee9'):
    s.box(x-w/2,x+w/2,y-.84,y+.84,k,fill);t(x,y-.183,lab,.277,k,False);t(x,y+.291,desc,.211,k,False)
 t(4.15,.453,'01    /    ALIMENTAÇÃO DO QDE',.338,'a')
 s.line(3.09,2.34,25.04,2.34,'eq');s.line(10.14,2.34,10.14,6.113,'eu');s.line(3.09,6.113,10.14,6.113,'eu')
 box(3.09,2.34,5.38,'QDG   /   C34','entrada e proteção CA')
 box(10.14,2.34,5.89,'INVERSOR   /   5 kW*','com transferência isolada')
 box(17.84,2.34,5.65,'SAÍDA DE RESERVA','proteção e corte próprios')
 box(25.04,2.34,5.14,'QDE','subsolo   /   220 V')
 box(3.09,6.113,5.38,'2 × 5,12 kWh','LiFePO4 e BMS','eu','ede2ed')
 box(10.14,6.113,5.89,'PROTEÇÃO CC','corrente de falta e corte','eu','ede2ed')
 s.line(25.04,3.18,25.04,4.29,'eq');s.line(14.59,4.29,25.04,4.29,'eq')
 for j,c in enumerate([k for k in circs if k['quadro']=='QDE']):
    x=14.59+j*2.685;s.line(x,4.29,x,5.83,'eq');box(x,6.113,2.458,c['id'],['B3','aeração','geladeira','luz','rede'][j])
 t(13.91,8.103,'C34 ATÉ O INVERSOR   /   VER 33      •      RETORNO AO QDE A 2.640 VA*   /   21 m    12 A    16 A*    10 mm²*    0,52%',.237,'ef')
 s.line(0,9.195,27.8,9.195,'n')
 t(4.03,10.487,'02    /    AUTONOMIA PROJETADA',.321,'a')
 for i,fr in enumerate([0,.25,.5,1]):
    y=12.249+i*1.688;w=310+1100*fr;h=7372.8/w
    t(2.361,y,'B3   /   '+str(round(100*fr))+'%',.278);t(5.32,y,str(int(w))+' W',.268,'ef')
    s.box(7.14,25.42,y-.348,y+.348,'base','f2f2ed');s.box(7.14,7.14+18*h/24,y-.348,y+.348,'eg','347063')
    t(26.593,y,num18(h)+' h',.316,'eq')
 t(13.9,19.303,'10,24 kWh   ×   80% DE USO   ×   90% DE RENDIMENTO     =     7,37 kWh ÚTEIS EM CA',.302)
 t(13.9,20.462,'* Potências de estudo. Retorno condicionado a limite e proteção próprios. Confirmar partida, cabos e queda acumulada.',.25,'ef')
 s.write([('O que permanece ligado',['Geladeira 90 W médios, aeração 120 W,','luzes 60 W e rede 40 W. B3 a 1.100 W','enquanto ligada. Alarme com bateria','própria. Ar, oficina, B4 e E17 ficam fora.']),('Segurança',['Banco em abrigo técnico externo, seco,','sombreado e ventilado, fora de enchentes.','Ver instruções de fabricante, afastamentos,','risco de incêndio, BMS, proteção CC,','temperatura e acesso restrito.']),('Subsolo',['D1 controla a reserva. Exigir cota seca,','parede seca e ausência de tubulações','sobre os painéis. Se houver risco de água,','rever localização. Testar B3 em ilha.']),('Limites',['Sem recarga solar na falta de rede neste','cenário. Confirmar pico, autonomia real,','neutro, PE, DR e anti-ilhamento. Integrar','com FV apenas com aparelhos compatíveis.'])])


def selo17(s,x,y,n,k,esc=1):
 u=s.u*esc
 ty={'L':'el','T':'et','U':'eu','B':'ef','S':'es','R':'eb'}[k]
 def p(pts):s.path([(x+a*u,y+b*u) for a,b in pts],ty,True,white,k=='R')
 if k=='T':p([(-.277,.183),(.277,.183),(0,-.303)])
 elif k=='L':s.circ(x,y,.203*u,ty,'fff1d9')
 elif k=='B':s.circ(x,y,.216*u,ty,'fde9dc')
 elif k=='S':s.circ(x,y,.139*u,ty,'deecdf')
 elif k=='R':p([(-.259,0),(0,-.268),(.259,0),(0,.268)])
 else:s.box(x-.197*u,x+.197*u,y-.181*u,y+.181*u,ty,'f1e8f6')
 s.text(x,y+(.054*u if k=='T' else 0),n,(.17 if k!='T' else .145)*esc,ty,False)
def pav17(n):
 idx,label,base,center,scale={'T':('26','Térreo',lambda:ground('C',True),(8,9.2),100),'S':('25','Subsolo',lambda:basement(True),(9.61,8.42),90),'M':('27','Mezanino',lambda:upper('I',True),(9.705,5.03),83)}[n]
 s=Sheet(idx+'-Eletrica-'+n,'Elétrica   /   '+label,'PONTOS DE USO    •    C + I',scale,center)
 t=s.text
 for key,ty,v,closed,fill,dash in base().vec:
    if ty=='path' and key in ('w','d','v','base','n','l','m') and (key!='m' or closed):
        if n=='M' and key=='n' and max(pt[1] for pt in v)>14:v=[(x,min(y,14.05)) for x,y in v]
        s.path(v,key,closed,('ced7d2' if key=='w' else 'f7f6f0') if fill else None,dash)
 labels={'S':[(2.18,3.24,'ESCRITÓRIO'),(10.06,2.93,'DEPÓSITO'),(7.846,3.46,'BANHO'),(2.22,8.82,'TÉCNICA'),(8.32,6.48,'OFICINA'),(5.78,14.35,'GARAGEM')],'T':[(2.14,2.74,'SUÍTE 1'),(10.12,2.99,'QUARTO'),(10.1,7.11,'SUÍTE 2'),(2.1,5.58,'DESPENSA'),(2.1,7.55,'COZINHA'),(-2.1,2.67,'LAVANDERIA'),(-1.95,6.11,'GOURMET'),(8.24,8.41,'SOCIAL'),(10.49,8.4,'BANHO'),(2.31,12.31,'JANTAR'),(9.5,12.4,'ESTAR'),(5.85,12.41,'SALÃO')],'M':[(1.84,2.57,'BANHO'),(2.26,5.5,'CLOSET'),(2.31,8.8,'SUÍTE MASTER'),(9.41,2.32,'SALA DE VÍDEO'),(10.2,7.04,'ROUPARIA'),(9.64,9.49,'GALERIA')]}
 for x,y,lab in labels[n]:t(x,y,lab,.213,'t')
 if n=='T':
    s.box(11.85,12.17,4.33,5.53,'eq','365066');t(12.61,4.93,'INV / QFV',.197,'eq',True,90)
    s.path([(11.97,4.92),(11.97,5.49),(7.025,5.49)],'ef',dash=True)
    t(8.32,5.49,'CA AO SUBSOLO',.182,'ef')
    t(2.21,18.96,'VARANDA',.195)
 if n in ('M','T'):
    s.circ(7.025,2.43,.16,'eu',white);t(7.71,2.43,'C17',.197,'eu')
    s.circ(4.575,1.12,.128,'hb',white);t(3.94,1.12,'B4',.203,'hb')
    if n=='M':t(5.9,12.17,'VAZIO SOBRE O SALÃO',.29,'a')
 if n=='S':
    quadros18(s)
    s.path([(4.5,7.48),(7.025,7.48),(7.025,2.43)],'eu',dash=True);t(7.77,2.43,'C17',.221,'eu')


 if n=='S':t(5.87,-1.27,'COMANDO DA ESCADA EM C05',.22,'a')
 t(5.78,3.55 if n=='S' else 3.31,'ESCADA',.20)
 cols=[c for c in circs if c['nivel']==n]
 for c in cols:
    for x,y in c['pontos']:selo17(s,x,y,c['id'][1:],'R' if c['reserva'] else c['tipo'])
 for x,y in EL['comandos'][n]:selo17(s,x,y,'S','S')
 x=14.1 if n=='T' else 13.69;u=s.u;y=1.39 if n=='T' else center[1]-8.65*u
 t(x+3.37*u,y,'CIRCUITOS   /   '+label.upper(),.302)
 for i,c in enumerate(cols):
    yy=y+(.85+i*.694)*u
    s.box(x,x+6.85*u,yy-.3*u,yy+.3*u,'base',warm if i%2==0 else white)
    t(x+.583*u,yy,c['id'],.215,'eu' if c['reserva'] else 't',False);t(x+3.817*u,yy,c['uso'],.215,'t',False)
 yy=y+(1.45+len(cols)*.694)*u
 for j,(k,lab) in enumerate([('L','Luz'),('S','Comando'),('T','Tomada'),('U','Uso específico'),('R','Previsão'),('B','Bomba')]):
    X=x+(.45+(j%2)*3.18)*u;Y=yy+.79*(j//2)*u;selo17(s,X,Y,'S' if k=='S' else '00',k);t(X+1.52*u,Y,lab,.201,'a')
 t(x+3.4*u,yy+2.48*u,'NÚMERO NO SÍMBOLO   =   CIRCUITO',.202,'t')
 spec={'T':['Controle na casa técnica. Ver 37.','C17 sobe pela lateral da escada.','QFV e inversor na face oeste, em estudo.','Separar trajetos de potência e de água.'],'M':['Comando da escada compartilhado com C05.','Reservar a alimentação do exaustor EX2.','Preservar faixas de acesso à prumada.','C27 é uma reserva para o boiler, na torre.'],'S':['Confirmar ventilação, umidade e alagamento.','Manter quadros fora de áreas inundáveis.','Q3 ao lado do QDE, dedicado à B3.','Separar dados do escritório e potência.']}[n]
 s.write([('Leitura',['Os símbolos indicam funções e circuitos.','A posição é uma referência de estudo.','As linhas tracejadas indicam rotas gerais.','Não definem o percurso dos eletrodutos.']),('Neste nível',spec),('Tomadas e cargas',['Conferir pontos mínimos por área e perímetro,','bancadas, vãos, móveis, alturas e zonas de','banho. Ajustar às cargas reais e ao uso.','Dimensionar pontos próprios para cargas','que exigem circuitos independentes.']),('Proteções',['Ver o quadro geral nas folhas 29 e 30.','Prever PE e desligamento automático.','DR de até 30 mA onde aplicável.','Rever queda de tensão e curto-circuito.'])])

def lote17():
 s=Sheet('28-Eletrica-Lote','Entrada e instalações externas','RUA NORTE    /    LOTE',400,(8,20.1));t=s.text
 s.box(*P['lote'],'n','f5f7ef');s.box(-.15,11.85,-.15,17.35,'w',white)
 s.box(-3.85,-.15,-.95,10.2,'n',warm)
 s.path(G['lago'],'l',True,water);s.box(*P['tanque'],'l',water)
 s.path([(5.6,17.35),(5.6,35.5),(6.65,35.5),(6.65,52),(5.63,53.82),(11.67,53.82),(10.65,52),(10.65,35.5),(11.7,35.5),(11.7,17.35)],'z',True,warm)
 s.path([(-22,59.79),(.65,59.79),(5.63,53.82),(11.67,53.82),(16.65,59.79),(38,59.79)],'w')
 s.circ(-9,36,3.2,'p',garden);s.box(26.5,30.5,-7,-4,'n',wood);s.box(31.5,35,26,29,'n',wood)
 for k in ['P1','C1']:
    x,y,r,v=A[k];s.circ(x,y,r,'b' if k=='P1' else 'g',water)
 jardim(s,False);s.circ(-13.45,57.97,.68,'eu',white)
 s.path([(18.3,59.67),(18.3,44),(14,34),(14,19.1),(13,17.52),(13,7.48),(4.5,7.48)],'eq')
 s.path([(4.5,7.48),(3.46,6.12),(3.46,16.6),(-6.38,16.6),(-6.38,13.65)],'ef',dash=True)
 s.path([(-2.4,16.6),(-2.4,13)],'ef',dash=True)
 s.path([(4.5,8.28)]+Q['rota']+[(-13.45,57.97)],'eu')
 s.path([(4.5,7.48),(4.65,3.28),(11.85,3.28),(11.85,4.93)],'ef')
 for x,y in [(4.5,7.48),(11.85,4.93),(4.5,8.95),(18.3,59.67)]:s.box(x-.58,x+.58,y-.76,y+.76,'eq','284252')
 s.circ(4.5,8.95,.38,'qa','bc5036');t(1.87,10.13,'M3',.226,'qa')
 for c in circs:
    if c['id'] in ['C31','C34']:
        a,b=c['pontos'][0];s.line(a,b,19,b-1,'eu');t(21.91,b-1,'C31   /   UE' if c['id']=='C31' else 'C34   /   BANCO',.224,'eu');s.box(a-.46,a+.46,b-.46,b+.46,'eu','ae8db6');continue
    if c['nivel']=='L' and c['id'] not in ('C18','C19','C20','C21'):
        for x,y in c['pontos']:selo17(s,x,y,c['id'][1:],'R' if c['reserva'] else c['tipo'],1.12)
 for x,y,lab,k in [(5.84,9.43,'QDG','eq'),(9,1.68,'QFV','ef'),(-9.19,13.49,'P1','hb'),(-2.33,10.34,'C1','eg'),(-9.41,19.78,'C21   /   Q3','eu'),(-4.59,57.99,'B3','eu'),(-9.47,-7.1,'LAGO','et'),(23.76,-16.9,'TILÁPIAS','et'),(30.11,-2.6,'GALINHEIRO','a'),(33.46,31.03,'CABRAS','a'),(-9.02,41.6,'PRAÇA','a'),(23.36,56.45,'MEDIÇÃO','eq'),(23.4,58.26,'E DPS','ed'),(8.12,62.28,'RUA NORTE','a'),(21.8,40.6,'ENTRADA','eq'),(-10.7,15.81,'18 / 19','ef'),(.05,13.32,'20','ef'),(9.78,50.28,'23','ef')]:t(x,y,lab,.229,k)
 s.line(18.3,59.67,21.27,57.55,'eq');s.line(18.3,40.6,19.19,40.6,'eq')
 for j,(lab,desc) in enumerate([('C18   /   B4','Serviço da torre'),('C19   /   B1','Caixa superior'),('C20   /   B2','Chuva e reposição'),('C21   /   B3','Drenagem e alarme'),('C22   /   LUZ','Caminho e jardim'),('C23   /   MOTOR','Portão e comandos'),('C24   /   LAGO','Apoio sob consulta'),('C25   /   TANQUE','Aeração'),('C26   /   PRAÇA','Chafariz'),('C36   /   APOIO','Animais · previsão')]):
    y=-7.8+5.25*j;t(50,y,lab,.23,'eq');t(50,y+1.49,desc,.21,'a')
 s.write([('Entrada a aprovar',['Local indicativo na testada norte.','Conferir distribuidora, padrão, medição','bidirecional e posição do DPS de origem.','O traço escuro chega ao QDG no subsolo.']),('Caminhos externos',['Trajetos funcionais de entrada e bombas.','Pontos isolados representam destinos.','Calcular distâncias, queda de tensão,','proteção mecânica e separação de redes.']),('B3   /   Automático',['M3 em Q3 no subsolo. A energia','de reserva passa por transferência própria.','Ver folhas 21, 22 e 31. Alarme com fonte','independente. Manter o painel acessível.']),('Áreas especiais',['Lago, fontes, tanques e instalações com','animais exigem estudo próprio de volumes,','separação, muito baixa tensão de segurança','quando aplicável e equipotencialização.','Os símbolos não são tomadas na água.'])])
def quadro(s,x,y,w,h,title,sub='',c='eq',fill='edf1ee'):
 s.box(x-w/2,x+w/2,y-h/2,y+h/2,c,fill)
 s.text(x,y-(.206 if sub else 0),title,.278,'t',False)
 if sub:s.text(x,y+.223,sub,.222,c,False)
def uni17():
 s=Sheet('29-Unifilar','Quadro geral   /   unifilar','SUBSOLO    •    ESQUEMA FUNCIONAL',100,(14,11))
 t=s.text
 def q(x,y,w,a,b='',c='eq',bg='edf1ee'):quadro(s,x,y,w,1.4,a,b,c,bg)
 def tap(x,y,k='eq'):s.circ(x,y,.075,k,style[k][1])
 t(3.23,.32,'01    /    REDE E GERAÇÃO',.30,'a')
 s.line(2.05,2,20.21,2,'eq')
 q(2.05,2,3.56,'REDE BT','padrão local')
 q(6.73,2,4.39,'ENTRADA','proteção + medição')
 q(12.26,2,4.53,'DG  /  SECCIONAMENTO','curto + sobrecarga')
 q(20.21,2,5.17,'QDG   /   BARRAMENTO','rede e geração identificadas','eq','d2e7de')
 s.line(20.21,2.7,20.21,6.02,'eq')
 s.line(6.73,2.7,6.73,3.44,'ed');q(6.73,4.14,4.39,'DPS   /   ORIGEM','retaguarda coordenada','ed','f9e2d7')
 s.line(6.73,4.84,6.73,5.33,'eg');t(6.73,5.51,'BEP / PE',.218,'eg')
 s.line(20.21,4.14,15.21,4.14,'ed');tap(20.21,4.14)
 q(15.21,4.14,4.59,'DPS   /   QDG','em derivação + retaguarda','ed','f9e2d7')
 s.line(15.21,4.84,15.21,5.33,'eg');t(15.21,5.51,'PE',.218,'eg')
 s.line(22.79,2,25.36,2,'ef');s.line(25.36,2,25.36,4.14,'ef')
 q(25.36,4.14,4.12,'FV   /   QFV','proteção no QDG   •   31','ef','faead5')
 s.path([(25.17,2.94),(25.36,2.59),(25.55,2.94)],'ef')
 t(2.56,5.36,'02    /    SAÍDAS',.29,'a')
 s.line(2.31,6.02,25.14,6.02,'eq');tap(20.21,6.02)
 for i,(c,lab,s1,s2,s3) in enumerate([('01  –  16','INTERIORES','Luz e tomadas','Por circuito','+ cargas específicas'),('17','TORRE','E17   /   interior','PE + tampa','Seccionar no QDG'),('18  –  20','B4   /   B1   /   B2','Pressão e recalque','Proteção de motor','Nível e falta de água'),('34','BANCO  /  QDE','Inversor e transferência','21 / 25 / 28 / 32 / 33','Ver 31 e 35'),('22 – 24 / 26 / 36','EXTERIOR','Jardim e produção','Proteções por uso','Estudar áreas molhadas'),('27 / 29 – 31 / 35','EQUIPAMENTOS','Ar, apoio e reservas','Circuitos próprios','Confirmar modelos')]):
    x=2.31+i*4.566
    s.line(x,6.02,x,14.97,'eq');tap(x,6.02);t(x,6.83,'C'+c,.239,'eq')
    q(x,8.23,4.04,'DDR  /  30 mA' if i==1 else 'DJ  +  DR*','exclusivo' if i==1 else 'por circuito','et','e2eff4')
    q(x,10.96,4.04,lab,s1,'eq')
    q(x,13.59,4.04,s2,s3,'es','e8eee3')
    s.line(x,14.29,x,15.51,'eg');tap(x,15.51,'eg')
 s.line(.33,15.51,27.21,15.51,'eg')
 t(13.88,16.09,'PE   /   PROTEÇÃO CONTÍNUA A TODAS AS MASSAS E AOS PONTOS PREVISTOS',.241,'eg')
 s.line(2.31,15.51,2.31,18.08,'eg');s.line(2.31,18.08,14.22,18.08,'eg')
 q(2.31,18.08,3.98,'BEP','equipotencialização','eg',wet)
 q(8.11,18.08,5.27,'ATERRAMENTO','eletrodos e verificação','eg',wet)
 q(14.22,18.08,5.19,'MASSAS E METAIS','FV, torre e redes a avaliar','eg',wet)
 q(23.3,18.08,7.91,'N   /   NEUTRO QUANDO APLICÁVEL','isolado do PE após a separação','et','e2eff4')
 t(13.84,20.05,'* DR conforme circuito, esquema de aterramento e equipamento. DJ protege contra sobrecorrentes. DDR reúne as duas funções.',.26)
 t(13.84,20.88,'Grupos de leitura. Cada saída tem proteção própria. Sem indicação de fases, polos, correntes, cabos ou ligação de bornes.',.236,'a')
 s.write([('01   /   Origem',['Confirmar rede, tensão, fases, esquema de','aterramento e corrente de curto-circuito.','Coordenar proteção de entrada, medição,','DG e proteção do ramal de geração.']),('02   /   Surtos',['DPS em paralelo. Avaliar tipo 1 ou 1+2','na origem se houver corrente de raio.','Coordenar tipo 2 no QDG e nos painéis','afastados. Verificar sinal e automação.','O DPS não substitui o SPDA.']),('03   /   Choque e sobrecarga',['DDR até 30 mA em C17. Prever alta','sensibilidade nos demais casos exigidos.','Compatibilizar tipo com corrente residual,','inversores e comandos eletrônicos.','Sem neutro comum após DRs distintos.']),('04   /   Continuidade',['Setores agrupados apenas no desenho.','C17 e C21 não compartilham DR terminal.','Validar seletividade, atuação e reserva.','Ver folhas 30 e 31 antes de especificar.'])])

def tabela17():
 s=Sheet('30-Circuitos','Quadro de circuitos','QDG    •    ESTUDO DE CARGAS',100,(14,11))
 t=s.text
 for j in range(2):
    x=.2+j*14.04
    t(x+6.74,.343,('01 a 18    /    Casa e torre','19 a 36    /    Redes e equipamentos')[j],.342)
    s.box(x,x+13.4,1.118,1.995,'eq','d5e6de')
    for a,lab in [(1,'ID'),(2.37,'FOLHA'),(6.72,'USO'),(10.53,'PTS'),(12.196,'PROT.')]:t(x+a,1.538,lab,.232,'t',False)
    for i in range(18):
        c=circs[i+j*18];yy=2.515+.956*i
        s.box(x,x+13.4,yy-.478,yy+.478,'base','f9eddd' if c['reserva'] else ('f2f6f2' if i%2==0 else white))
        k={'S':'25','T':'26','M':'27','R':'24','L':'28'}[c['nivel']]
        pf=c['perfil']
        for a,lab in [(1,c['id']),(2.37,k),(6.72,c['uso']),(10.53,str(len(c['pontos']))),(12.196,pf)]:
            t(x+a,yy,lab,.25,'t' if a in (1,6.72) else 'eb' if c['reserva'] else 'eq',False)
 for i,lab in enumerate(['Fundo ocre   /   Equipamento ou reserva a confirmar. PTS conta símbolos em planta. Não equivale a tomadas mínimas ou módulos DIN.','C27 fica na torre, junto ao boiler. EX1 e EX2 entram no levantamento de C05 e C14. C17 e B4 têm proteções independentes.','C34 atende ao inversor. No QDE ficam C21, C25, C28, C32 e C33. Ver hipóteses de demanda nas folhas 33 a 35.']):
    t(13.92,20.015+.66*i,lab,.242,'a' if i else 't')
 s.write([('Leitura',['A numeração acompanha as plantas.','A lista inclui previsões. Rever quantidades,','potências e necessidade de novos circuitos.','O painel 3D é uma referência de setores.']),('A   /   B   /   C',['A · sobrecorrente, PE e DR conforme uso.','B · incluir DR de até 30 mA. Avaliar DDR','individual para iluminação e tomadas.','C · C17 exclusivo com DDR de até 30 mA,','PE e proteção para uso em área úmida.']),('M   /   E   /   X',['M · proteção do motor, seccionamento,','sobrecarga, curto, DR aplicável e comando.','E · Q3 com transferência e alarme próprio.','X · área especial. Exige projeto específico.','Nenhum perfil dispensa DPS coordenados.']),('Antes da montagem',['Conferir tensão e equipamentos. Calcular','correntes, cabos, curto, seletividade e','proteção diferencial. Manter espaço para','expansão, aquecimento e manutenção.'])])
def fv17():
 s=Sheet('31-Solar-B3','Solar e alimentação de emergência','QFV E Q3    /    FONTES',100,(14,11))
 t=s.text
 def b(x,y,w,a,h,c='eq',bg='edf1ee'):quadro(s,x,y,w,1.61,a,h,c,bg)
 t(4.81,.39,'01   /   ENERGIA FOTOVOLTAICA',.322,'a')
 s.line(2.83,2.43,25.03,2.43,'ef')
 for i,(lab,sub) in enumerate([('CAMPO FV','51 × 600 Wp   /   estudo'),('PROTEÇÃO CC','gPV* + corte sob carga'),('INVERSOR','anti-ilhamento'),('QUADRO FV   /   CA','DJ + seccionamento'),('QDG   /   GERAÇÃO','DJ próprio no barramento')]):
    x=2.83+i*5.55;b(x,2.43,4.89,lab,sub,'ef','f8ead3' if i<2 else 'e5eeec')
    if i<4:s.path([(x+2.64,2.294),(x+2.89,2.43),(x+2.64,2.566)],'ef')
 for x,lab,sub in [(5.6,'DPS FV   /   CC','específico fotovoltaico'),(16.7,'DPS   /   CA','coordenar com QDG')]:
    s.line(x,2.43,x,5.35,'ed');s.circ(x,2.43,.074,'ed','ac4b33')
    b(x,5.35,4.96,lab,sub,'ed','fbe3da');s.line(x,6.155,x,6.99,'eg');s.circ(x,6.99,.069,'eg','00785c')
 s.line(2.83,6.99,23.53,6.99,'eg')
 t(12.34,7.55,'PE   /   BEP      •      ESTRUTURA FV, MASSAS E SPDA A COMPATIBILIZAR',.26,'eg')
 t(23.44,4.94,'* Fusíveis de série se exigidos',.23,'a');t(23.44,5.53,'por corrente reversa e fabricante.',.228,'a')
 t(13.92,8.55,'Separar os trajetos CA e CC. Avaliar proteção nas duas pontas das linhas longas. A parte CC pode estar energizada sob luz.',.249)
 s.line(.17,9.69,27.8,9.69,'base')
 t(5.36,10.68,'02   /   DRENAGEM   •   C21 INDEPENDENTE',.312,'a')
 s.path([(3.22,13),(6.53,13),(6.53,14.68),(10.26,14.68)],'et')
 s.path([(3.22,16.41),(6.53,16.41),(6.53,14.95),(10.26,14.95)],'eu')
 s.line(10.26,14.83,24.96,14.83,'eq')
 b(3.22,13,5.51,'REDE   /   C34','QDG no subsolo','et','e4edf4')
 b(3.22,16.41,5.51,'BANCO   /   LFP','BMS e proteção CC','eu','ebe5f4')
 b(10.26,14.83,5.86,'INVERSOR   /   QDE','transferência e saída C21','eu','ebe5f4')
 b(17.56,14.83,6.32,'Q3   /   SUBSOLO','corte, DPS, DR* e proteção de B3')
 b(17.56,11.81,5.5,'M3   /   TAMPA Q3','pulso para solicitar um ciclo','es',wet)
 s.line(17.56,12.616,17.56,14.019,'es',True)
 b(24.96,14.83,4.96,'B3   /   PB3','bomba de emergência')
 s.path([(24.96,15.64),(24.96,18.53),(17.56,18.53)],'es',dash=True)
 b(17.56,18.53,6.32,'ALARME AUTÔNOMO','níveis, falha e falta de energia','es',wet)
 t(23.41,19.094,'Sinais do poço e jardim',.237,'es')
 t(13.95,20.74,'* DR compatível com a carga e o aterramento em cada fonte. O sistema fotovoltaico conectado à rede não garante energia na falta da rua.',.238)
 s.write([('Fotovoltaico',['30,6 kWp é potência nominal em CC.','Dimensionar séries, MPPT, tensão a frio,','corrente reversa, cabos, retaguarda e','poder de interrupção nos dois lados.','O desenho não fixa o número de inversores.']),('Proteções e manutenção',['Avaliar detecção de arco e desligamento de','emergência conforme equipamento e regras','locais. Confirmar DR e monitor de corrente','residual do inversor. Identificar fontes.']),('Drenagem',['A transferência evita retorno à rede.','Verificar partida de B3, autonomia, neutro,','aterramento, seletividade e falha da fonte.','Manter o alarme fora do circuito de força.']),('Condições de liberação',['A transferência e a fonte são propostas.','Manter S1 por gravidade. B3 só opera','com destino livre e autorizado. Validar as','proteções em cada modo de operação.'])])


def cinema20():
 s=Sheet('36-Cinema','Cinema   /   Luz e som','MEZANINO     •     +2,95 m',32,(10.47,2.89))
 t=s.text;b=s.box;w=s.wall
 b(7.1,11.70,0,5.90,'base','f8f6ef')
 w('x',-.075,6.95,11.85);w('x',5.975,6.95,11.85)
 w('y',7.025,0,5.90,[(4.6,5.45,'q+')]);w('y',11.775,0,5.9,[(1,1.8,'v')])
 s.dim(7.1,11.7,-.15,-.453,lab='4,60 m');s.dim(0,5.9,6.95,6.531,True,lab='5,90 m')
 b(7.515,11.285,.043,.107,'w','1d3937')
 b(7.66,11.14,.11,.485,'m',wood)
 for x in (7.38,11.42):
    b(x-.13,x+.13,.1,.422,'eq','2d4941')
    s.circ(x,.263,.069,'d','fffbef')
 t(9.40,.312,'TELA    /    3,77 m',.269,'t',False)
 b(7.424,11.376,1.185,4.135,'m','e1e5d8')
 for k in range(46):
    a=7.49+.084*k
    s.line(a,1.21,a,4.105,'base')
 b(7.60,11.20,3.39,4.364,'l','516562')
 for i in range(4):
    x=7.735+i*.834
    b(x,x+.815,3.442,4.147,'m','b2c2bd');b(x,x+.815,4.16,4.315,'l','92a49e')
 b(8.7,10.10,2.30,2.9,'m',wood)
 for x,ys in [(7.26,[1.46,3.38]),(11.54,[2.39,4.06,5.27])]:
    for y in ys:
        b(x-.055,x+.055,y-.49,y+.49,'t','c18862')
        for j in range(14):s.line(x-.058,y-.445+.069*j,x+.058,y-.445+.069*j,'t')
 for x in [8.075,9.4,10.725]:b(x-.588,x+.588,5.818,5.9,'l','596969')
 b(9.325,10.335,5.658,5.896,'a','e6e3dd')
 t(9.83,5.766,'EV 05',.211,'t',False)
 t(9.4,1.601,'SALA DE VÍDEO',.396,'t');t(9.4,1.842,'27,14 m²    /    medidas internas',.255,'a')
 t(9.39,2.59,'TAPETE DE LÃ',.246,'a',False)
 t(9.41,4.867,'Absorção lateral e traseira',.249,'a')
 t(9.41,5.085,'Vedação na passagem das linhas de ar',.211,'t')
 b(11.594,11.694,.944,1.856,'qa','c17645')
 for v in (4.638,5.412):s.circ(7.059,v,.041,'qa','c17645')
 s.line(7.049,4.68,7.049,5.37,'qa',True)
 t(7.846,4.92,'P02   /   PORTA',.229,'qa')
 s.line(7.135,5.043,7.87,5.043,'qa');s.dim(4.6,5.45,6.94,6.75,True,lab='0,85')
 t(11.19,1.058,'P01',.258,'qa');s.line(11.326,1.045,11.60,1.045,'qa')
 t(9.40,6.184,'PLANTA     /     VER TAMBÉM 04 E 07',.237,'a')
 # Elevação com coordenadas locais em escala. Referência do peitoril no piso do mezanino.
 x=13.32
 t(x,.04,'01    /    JANELA OESTE',.287,'qa')
 t(x,.258,'Elevação interna',.241)
 t(x,.45,'Vão de 0,80 × 0,87 m',.23,'a')
 b(x-1,x+1,.788,3.965,'base','f4eee4')
 base=3.965
 b(x-.4,x+.4,base-2.37,base-1.50,'v','d7ebeb')
 b(x-.414,x+.414,base-2.405,base-1.483,'m','434f4e')
 b(x-.464,x+.464,base-2.514,base-2.405,'t','1c3834')
 for i in (-1,1):b(x+.421*i-.022,x+.421*i+.022,base-2.405,base-1.443,'t','1c3834')
 b(x-.42,x+.42,base-1.495,base-1.451,'a','b7683f')
 b(x-.065,x+.065,base-1.46,base-1.436,'l',wood)
 s.dim(x-.4,x+.4,base-2.529,1.11,lab='0,80 m')
 s.dim(base-2.37,base-1.50,x+.472,x+.762,True,lab='0,87 m')
 s.dim(base-1.50,base,x+.45,x+.762,True,lab='1,50 m')
 t(x,2.008,'BLACKOUT',.211,'a')
 t(x,2.974,'Guias opacas',.244,'t',False)
 t(x,3.183,'Barra inferior com vedação',.218,'a',False)
 t(x,3.579,'Puxador manual sem cordão',.221,'a',False)
 s.line(x-1,base,x+1,base,'t')
 t(x,4.209,'Piso do mezanino   /   +2,95 m',.213,'a')
 t(x,4.726,'02    /    PORTA DE ABRIR',.272,'qa')
 t(x,5.081,'Folha de núcleo maciço',.242)
 t(x,5.308,'Guarnição contínua no batente',.221,'a')
 t(x,5.529,'Vedação retrátil junto ao piso',.221,'a')
 t(x,6.184,'VISTAS    /    F14   F23   F59',.237,'a')
 s.write([('01   /   Escurecimento',['P01 cobre o vão da fachada oeste.','Caixa superior, guias laterais e barra','inferior limitam frestas de luz. Verificar','alcance, abertura e acesso para limpeza.']),('02   /   Isolamento',['P02 separa a sala da galeria. Especificar','conjunto ensaiado de folha e batente.','Conferir vedação da esquadria, vidro,','tomadas, rodapé e passagens no forro.']),('03   /   Som na sala',['Tapete, sofá e painéis reduzem reflexos.','Prever bases resilientes nas caixas.','O grave pode passar pela laje. Verificar','o quarto de baixo e a suíte master.']),('04   /   Verificação',['Prever renovação de ar com atenuação.','Medir ruído de fundo e transmissão em','obra. O desempenho acústico depende','do conjunto e ainda não foi medido.'])])


def central21():
 s=Sheet('37-Central','Casa técnica   /   Controle e água','SUBSOLO   •   −2,95 m',26,(2.22,7.94))
 t=s.text;b=s.box;w=s.wall
 b(0,4.5,5.6,10.05,'base','faf8ee')
 w('x',5.525,0,4.5);w('x',10.2,0,4.5,[(1,1.9,'p-')],.30)
 w('y',-.15,5.45,10.35,th=.3);w('y',4.575,5.45,10.35)
 s.dim(0,4.5,5.45,5.168,lab='4,50 m');s.dim(5.6,10.05,-.30,-.59,True,lab='4,45 m')
 b(3.01,4.482,5.95,9.44,'n','e9eddf',True)
 b(.018,1.485,5.95,8.96,'n','e6f1f0',True)
 t(3.72,9.268,'MANOBRA LIVRE',.239,'eq',False)
 t(3.76,5.805,'01   /   COMANDOS',.281,'eq')
 t(.848,5.805,'02   /   REGISTROS',.281,'hb')
 for y,d,n,k in [(6.48,.726,'D1','eq'),(7.48,.82,'QDG','eq'),(8.28,.45,'QDE','eq'),(8.95,.33,'Q3 + M3','eq')]:
    b(4.298,4.5,y-d/2,y+d/2,k,'284945');t(3.674,y-.063,n,.287,k,False)
    t(3.674,y+.098,{'QDG':'GERAL','QDE':'ESSENCIAIS','Q3 + M3':'EMERGÊNCIA','D1':'RESERVA  /  BOMBAS'}[n],.202,'a',False)
 for l,k,n,y in P['central']['registros']:
    m='g' if k=='B2' else 'b'
    b(.023,.653,y-.343,y+.26,m,'fcfcf6')
    s.path([(-.84,y),(.236,y),(.236,y-.225),(-.84,y-.225)],m)
    b(.312,.371,y-.039,y+.039,'w','224848')
    s.line(.32,y,.463,y,'a');s.line(.48,y-.133,.48,y+.133,'a')
    t(1.033,y-.117,l+'   /   '+k,.244,m,False);t(1.033,y+.045,n,.207,'a',False)
 for y in (6.0,6.985,8.86):b(0,.65,y-.02,y+.02,'w','687976')
 t(.974,6.118,'NÃO POTÁVEL',.189,'g',False)
 t(.984,7.143,'POTÁVEL',.211,'b',False)
 t(2.245,7.412,'CENTRAL',.306);t(2.245,7.581,'20,03 m²',.238,'a')
 t(2.255,8.121,'ACESSO',.233);t(2.255,8.249,'RESTRITO',.233)
 s.path([(1.45,10.57),(1.45,9.55),(2.245,9.55),(2.245,8.614)],'n',dash=True)
 s.path([(2.17,8.743),(2.245,8.61),(2.32,8.743)],'a')
 t(2.44,10.674,'ENTRADA PELA GARAGEM',.228,'a');t(.754,9.545,'DUTOS',.186,'n')
 for y in (9.12,9.56):b(0,.15,y-.12,y+.12,'n','c9d4d1')
 t(3.45,9.79,'FOTOS   /   53   57   61',.224,'a')
 s.write([('01   /   Parede seca',['D1 reúne a reserva, B1, B4, B2 e RG0.','QDG geral, QDE essenciais. Em Q3,','M3 pede um ciclo sem ignorar travas.','Banco e inversor no abrigo exterior.','Preservar o comando local de segurança.']),('02   /   Volantes',['RG1 alimenta a caixa via B1.','RG4 atende H17 por B4.','RG2 isola a chuva de B2 antes da divisão.','Separar os circuitos e prever bloqueio','das bombas antes de fechar as saídas.']),('03   /   Gravidade',['RG0 na saída fria da torre, comandado','por D1 com manobra local de reserva.','Manter alívio e expansão do boiler.','RG3 permanece no poço de emergência.']),('04   /   Antes da obra',['Conferir cota de inundação e passagens.','Proteger painéis contra jatos e umidade.','Prever contenção, sensor de vazamento','e drenagem independente. Se alagar,','manter distância e cortar a montante.'])])
def obra21():
 s=Sheet('38-Etapas','Obra   /   O que fazer primeiro','PLANEJAMENTO   •   SEM ESCALA',100,(14,11))
 t=s.text;b=s.box
 t(13.96,.414,'CONTRATAR POR PACOTES    /    RESERVAR O CUSTO ATÉ O PRÓXIMO MARCO',.36,'t')
 for x,h in [(1.08,'ETAPA'),(5.326,'PACOTE'),(14.04,'EXECUTAR'),(23.34,'CONFERIR ANTES DE AVANÇAR')]:t(x,1.38,h,.249,'a')
 rows=[
 ('Projetos e sondagem','Estudar solo, drenagem, preços e licenças.','Fechar cotas e passagens antes de cavar.','Validar o uso do subsolo para morar.','A   /   Pausa antes de abrir o terreno.'),
 ('Terra e acesso','Subsolo, rampa e interface do visor.','Abrir valas por trechos prontos para fechar.','Proteger cavas, conter e drenar.','Reservar entrada de máquinas.'),
 ('Subsolo e fundação','Fundar, conter, drenar e impermeabilizar.','Preparar visor, passagens e laje do térreo.','Testar antes de fechar e reaterrar.','Fotografar e medir cada espera.'),
 ('Subsolo para morar','Banho, quarto, copa, escada e proteção.','Reservação, quadros e esgoto em serviço.','Apenas com testes e aprovação local.','B   /   Pausa se a moradia for liberada.'),
 ('Aço e cobertura','Desocupar para a montagem e os içamentos.','Pórticos, apoios, torre, telhas e calhas.','Verificar estabilidade sem o mezanino.','Proteger vãos e concluir a drenagem.'),
 ('Mudar para o térreo','Fechamentos, esquadrias e áreas de uso.','Ligar redes, saneamento e proteção pluvial.','Testar, separar a obra e obter licença.','C   /   Moradia se liberada.'),
 ('Mezanino e reserva','Concluir piso superior, suíte e cinema.','Completar escritório e acabamentos.','Instalar sistemas opcionais por uso.','Medir consumo antes de ampliar FV.'),
 ('Áreas de lazer','Acabar lago, deck, pomar e tanque de peixes.','Completar a praça, paisagismo e lazer.','Proteger bordas antes de encher.','Testar filtragem antes dos animais.')]
 for i,(tit,a,c,e,f) in enumerate(rows):
    y=2.86+i*2.311;fill='e4eee5' if i in (0,3,5) else 'f6f4ea' if i%2==0 else 'fffefa'
    b(.19,27.84,y-1.03,y+1.03,'base',fill);t(1.08,y,'0'+str(i+1),.406,'a',False);t(5.326,y,tit,.307,'t',False)
    for x,a1,a2 in [(14.04,a,c),(23.34,e,f)]:
        t(x,y-.257,a1,.25,'t',False);t(x,y+.257,a2,.241,'a',False)
    for x in [1.99,8.95,18.83]:s.line(x,y-.727,x,y+.727,'n')
 t(14,21.36,'02 a 04    /    Só interromper em situação estável, drenada e protegida. A etapa 04 não garante autorização de uso.',.266,'a')
 s.write([('01   /   Morar primeiro',['Confirmar uso e licença parcial antes da obra.','Prever verba até um estado protegido.','Cotar também o caminho direto ao térreo.']),('02   /   Exposição à chuva',['A laje será cobertura durante a primeira pausa.','Resolver caimentos, ralos, extravasor,','arremates, proteção e acesso pela escada.','Testar antes de ocupar.']),('03   /   Aço e torre',['Preferir bases protegidas na pausa longa.','Pórticos somente travados por projeto.','Verificar necessidade de diafragma do piso.','Prever 1.000 L, boiler e placas no cálculo.']),('04   /   Retomar a obra',['Prever saída da família nas fases de risco.','Orçar uma segunda mudança e estadia.','Só retornar com liberação técnica.','Consulte a sequência ilustrada no site.'])])


def banho22(s):
 q=P['moradia']
 s.wall('x',2.725,7.1,9);s.wall('y',8.925,2.8,5.2)
 s.box(*q['box'],'l','dce8e4');s.line(7.97,3.74,8.85,3.74,'v')
 s.circ(8.49,3.22,.119,'l',white);s.line(8.49,3.22,8.85,3.22,'l')
 s.line(7.98,3.02,8.67,3.02,'m')
 s.oval(8.43,4.16,.565,.398);s.box(8.64,8.824,3.96,4.36,'l',white)
 s.box(8.365,8.823,4.57,5.17,'m',wood);s.oval(8.575,4.87,.354,.398)
 s.line(7.15,5.407,9.188,5.407,'d');s.text(7.558,3.24,'DUCHA',.167,'l')
 s.text(7.642,4.625,'BANHO',.176)
def net22(s,af=True):
 for lab,pts in P['moradia']['redes'].items():
    if lab.startswith('AF') and not af:continue
    k={'EN':'hn','EC':'hg','AF':'b'}[lab[:2]];p=[]
    for x,y,z in pts:
        if not p or (x,y)!=p[-1]:p.append((x,y))
    if len(p)>1:s.path(p,k,dash=lab.startswith('AF'))
    s.circ(*p[0],.067,k,white)
 for x,y,m,t in [(13.8,4.16,'hn','EN'),(14.95,3.02,'hg','EC')]:
    s.circ(x,y,.462,m,white);s.text(x,y,t,.28 if af else .21,m)
def inst22():
 s=Sheet('40-Apoio','Banho e instalações','SUBSOLO   /   TRAÇADOS PARA ESTUDO',55,(10.22,5.52));t=s.text
 for k,ty,v,cl,fill,dash in basement(True,True).vec:
    if ty!='path' or (k in ('m','p','l','base') and min(y for x,y in v)<2.6) or k not in ('w','v','d','m','l','p') or min(x for x,y in v)<3.19 or max(y for x,y in v)>11:continue
    s.path(v,k,cl,fill,dash)
 s.box(4.65,11.7,10.05,10.35,'w','344643')
 s.line(3.5,5.53,4.65,5.53,'w');s.line(4.575,5.53,4.575,10.35,'w')
 net22(s)
 s.path([(8.76,3.94),(9.11,3.94),(9.11,5.157),(12.52,5.157)],'ex',dash=True)
 s.circ(12.52,5.157,.106,'ex',white)
 t(12.92,5.46,'EX-S',.237,'ex')
 s.circ(13.802,8.317,.21,'hn',white);s.circ(13.858,9.98,.21,'hg',white)
 t(14.495,8.318,'CI 01',.264,'hn');t(13.181,9.976,'G07',.243,'hg')
 s.dim(7.1,8.85,2.647,2.24);s.dim(2.8,5.2,7.025,6.546,True)
 t(8.008,1.34,'BANHO PERMANENTE',.286);t(7.967,1.742,'1,75 × 2,40 m antes dos revestimentos',.226,'a')
 t(7.68,3.4,'DUCHA');t(7.702,4.52,'4,20 m²');t(8.2,5.682,'PORTA DE CORRER',.212,'a')
 t(9.942,4.73,'QUARTO');t(9.93,5.56,'ACESSO',.196,'a')
 t(6.318,4.44,'CORREDOR',.19,'a',True,90)
 t(13.73,1.202,'DOIS RECALQUES EM ESTUDO',.28)
 t(13.8,1.641,'Não ligar ao poço da garagem ou à B3.',.227,'a')
 t(14.387,2.33,'Águas cinzas',.25,'hg');t(13.08,3.745,'Vaso',.267,'hn')
 t(7.96,8.697,'COPA  /  PREVER RETENÇÃO DE GORDURA',.23,'a');t(10.508,8.882,'LAVAR',.221,'a')
 t(5.447,6.882,'ÁGUA FRIA',.254,'b')
 t(5.62,7.24,'Alimentação a definir',.213,'b')
 t(8.125,10.761,'FECHAMENTO ATÉ A LAJE  /  GARAGEM ISOLADA',.252)
 t(13.41,10.775,'CI 01 e G07 por validar',.235,'a')
 s.write([('Recalque independente',['Piso a -2,95 m. CI 01 a -0,677 m.','O esgoto do subsolo precisa vencer a cota.','EN recebe somente o vaso. EC recebe ducha,','lavatório, lavagem e pia após caixa de gordura.','Validar a solução e os destinos antes da obra.']),('Água, ar e segurança',['Azul indica água fria. Prever P1 com pressão','própria até a torre operar e aquecimento.','Violeta indica o exaustor do banheiro.','Ventilar o esgoto em dutos independentes.','Compatibilizar tomadas de ar e fundações.']),('Energia da fase 04',['Dimensionar proteção e reserva de EN e EC,','alarme de nível alto e falha de energia.','Separar copa, lavadora, banho e ventilação.','Não incluídos no quadro inicial de 36 circuitos.']),('Operação',['Vedar e proteger as tampas. Garantir acesso.','Prever retenção e ponto de alívio adequado.','Suspender uso se o recalque falhar.','Volumes e traçados são indicativos.'])])


def axo22():
 s=Sheet('41-Crescimento','A casa por etapas','CORTES ESQUEMÁTICOS   /   SEM ESCALA',100,(14,11));t=s.text
 for j,(tit,sub) in enumerate([('02    Terra','Cava, contenção e acesso'),('03    Base','Subsolo e laje de cobertura'),('04    Moradia','Acesso coberto e espera selada'),('05    Montagem','Pórticos e telhado'),('06    Térreo','Fechamento e mudança'),('07    Casa','Mezanino, torre e geração')]):
    ox=4.58+(j%3)*9.56;oy=5.58+(j//3)*10.64
    def v(x,y,z):return (ox+.256*(x-6)-.224*(y-8.75),oy+.101*(x-6)+.116*(y-8.75)-.338*z)
    def surf(pts,c,l='m'):s.path([v(*p) for p in pts],l,True,c)
    def beam(a,b,l='w'):s.line(*v(*a),*v(*b),l)
    def rect(a,b,c,d,z,Z,p,p2,q):
        surf([(a,c,z),(b,c,z),(b,c,Z),(a,c,Z)],p);surf([(b,c,z),(b,d,z),(b,d,Z),(b,c,Z)],p2)
        surf([(a,c,Z),(b,c,Z),(b,d,Z),(a,d,Z)],q)
    surf([(-1,-1,-3),(13,-1,-3),(13,18.4,-3),(-1,18.4,-3)],'d2c6b5')
    if j==0:
        surf([(0,0,-3),(12,0,-3),(12,17.5,-3),(0,17.5,-3)],'dec8a7')
        surf([(0,0,0),(0,17.5,0),(0,17.5,-3),(0,0,-3)],'cbac89')
        surf([(0,0,0),(12,0,0),(12,0,-3),(0,0,-3)],'b79571')
        for a,b in [(0,0),(12,0),(0,17.5),(12,17.5)]:beam((a,b,-3),(a,b,.4),'a')
    else:
        rect(0,12,0,17.5,-3,0,'bcc1be','a7b3b1','e3e5df')
        surf([(0,17.5,-3),(12,17.5,-3),(12,17.5,0),(0,17.5,0)],'bdc7c1')
        surf([(5.6,17.5,-3),(11.7,17.5,-3),(11.7,17.5,-.55),(5.6,17.5,-.55)],'48605d')
        for y in [1,6.2]:surf([(12,y,-1.4),(12,y+3.4,-1.4),(12,y+3.4,-.5),(12,y,-.5)],'eef4ee','v')
        if j==1:surf([(4.6,0,0),(6.95,0,0),(6.95,3.4,0),(4.6,3.4,0)],'4b6157')
    if j==2:
        rect(4.4,7.2,0,4.9,0,2.6,'b28a63','ae7952','536659')
        for x in [.42,11.56]:
            for y in [.5,6,10,17]:rect(x-.18,x+.18,y-.18,y+.18,0,.09,'cb8251','cb8251','cb8251')
        for a,b in [((0,17.5,1),(12,17.5,1)),((12,17.5,1),(12,0,1))]:beam(a,b,'p')
        for x in range(0,13,2):beam((x,17.5,0),(x,17.5,1),'p')
        for y in range(0,18,2):beam((12,y,0),(12,y,1),'p')
    if j>2:
        h=lambda y:5.5+(10.05-y)*.1763
        for x in [0,4.6,7,12]:
            for y in [0,6,10,17.5]:beam((x,y,0),(x,y,h(y)))
            beam((x,0,2.95),(x,10,2.95))
        for y in [0,6,10]:beam((0,y,2.95),(12,y,2.95))
        if j>3:
            surf([(12,0,0),(12,17.5,0),(12,17.5,h(17.5)),(12,0,h(0))],'b47754')
            surf([(0,17.5,0),(12,17.5,0),(12,17.5,h(17.5)),(0,17.5,h(17.5))],'ce906d')
            for a,b in [(.2,4.25),(5.6,11.8)]:surf([(a,17.5,.08),(b,17.5,.08),(b,17.5,3),(a,17.5,3)],'9db9b9','v')
            for y,Y in [(.4,1.3),(3,4.1),(5.7,7),(8.5,9.6),(11,13.8),(14.6,16.5)]:
                surf([(12,y,.7),(12,Y,.7),(12,Y,2.4),(12,y,2.4)],'a2bfc1','v')
            for x in [1.5,3,7,8.5,10]:beam((x,17.5,.08),(x,17.5,3))
        def top(x,X,y,Y,d,c):
            surf([(a,b,h(b)+d) for a,b in [(x,y),(X,y),(X,Y),(x,Y)]],c,'r')
        top(-.65,12.35,-.76,19.5,.08,'657a76')
        for x in [3,7.8]:top(x,x+1.15,12.25,16.85,.1,'f8f6ed')
        if j==5:
            for x in range(7):
                for y in range(3):top(.25+x*1.64,1.74+x*1.64,5.13+2.14*y,7.1+2.14*y,.13,'324f64')
            rect(3.91,7.74,-.85,2.64,6.93,10.03,'ae7954','b57c56','e2ded0')
    t(ox,oy+4.11,tit,.362,'t')
    t(ox,oy+4.64,sub,.247,'a')
 s.write([('Como ler',['Os desenhos mostram os volumes em corte.','Terra, escoramentos e instalações foram','omitidos para facilitar a comparação.','Não usar o esquema para locar peças.']),('Quando morar',['04 depende da autorização de uso, do','isolamento da garagem e de todos os testes.','Acesso pelo topo da escada, protegido da chuva.','Ver as folhas 39 e 40.']),('Quando sair',['Desocupar antes de içar peças, montar os','pórticos ou intervir na proteção da moradia.','Prever isolamento e estadia fora.','Reabrir só após vistoria e liberação.']),('Quando completar',['06 prioriza o térreo. Reservar os apoios do','mezanino desde a fundação. O engenheiro','define quando executar o steel deck.','08 completa lago, produção e paisagismo.'])])



if __name__=='__main__':
 site();basement();ground('C');upper('I');roof();ground('A');upper('D');site(True);rede11();corte11();acesso11();interno11(False);interno11(True);banho11();ground('B');interno11(2);q3();detalhe();chuva();perf();frente();bomba();patamar();torre17();pav17("S");pav17("T");pav17("M");lote17();uni17();tabela17();fv17();ar18();cargas18();demanda18();banco18();cinema20();central21();obra21();basement(morar=True);inst22();axo22();book.save()
 (D/'pranchas.json').write_text(json.dumps(index,indent=2,ensure_ascii=False))
 print('PDF, DXF e SVG:',len(index))

