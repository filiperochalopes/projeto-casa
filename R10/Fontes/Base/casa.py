import bpy, math, os, sys, random, re, time
from pathlib import Path
from math import sin,cos,pi,atan2,radians,sqrt,ceil,floor
from mathutils import Vector, Matrix
from collections import defaultdict
root=Path(__file__).resolve().parent.parent
wdir=root/'work'; out=root/'outputs'
t0=time.time()
random.seed(32471)
U=random.uniform; pick=random.choice
assert bpy.app.background and not bpy.data.filepath
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.name="01   •   Sítio  |  Casa completa"
def coll(n,p=None):
    c=bpy.data.collections.new(n)
    (p or sc.collection).children.link(c);return c
B=coll('01   /   Subsolo     −2,95 m')
T=coll('02   /   Térreo       ±0,00 m')
M=coll('03   /   Mezanino    +2,95 m')
R=coll('04   /   Cobertura    10°')
L=coll('05   /   Sítio     60 × 80 m')
I=coll('06   /   Iluminação e câmeras')
def col(n,p):
    global C
    C=coll(n,p)
    return C
def lin(c):
    if type(c)!=str:return c
    return tuple(((int(c[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4))+(1,)
def material(n,c,r=.5,m=0,noise=None,coat=0,glow=0):
    a=bpy.data.materials.new(n); a.diffuse_color=lin(c);a.use_nodes=True
    nd=a.node_tree.nodes; link=a.node_tree.links.new
    p=nd.get('Principled BSDF')
    def setv(k,v):
        if k in p.inputs:p.inputs[k].default_value=v
    setv('Base Color',lin(c));setv('Metallic',m);setv('Roughness',r);setv('Coat Weight',coat);setv('Coat Roughness',.29)
    if glow:setv('Emission Color',lin(c));setv('Emission Strength',glow)
    if noise:
        c2,scale,dist,freq,*stretch=noise
        def add(ty,x,y):
            k=nd.new('ShaderNode'+ty);k.location=x,y;return k
        co=add('TexCoord',-1170,120).outputs['Object'];vec=co
        if stretch:
            v=add('VectorMath',-945,215);v.operation='MULTIPLY';v.inputs[1].default_value=stretch[0]; link(co,v.inputs[0]);vec=v.outputs[0]
        def tex(x,y,sc,vv):
            h=add('TexNoise',x,y);h.inputs['Scale'].default_value=sc;h.inputs['Detail'].default_value=4;h.inputs['Roughness'].default_value=.68;link(vv,h.inputs[0]);return h.outputs['Fac']
        base=tex(-720,235,scale,vec)
        ramp=add('ValToRGB',-410,250);ra=ramp.color_ramp
        ra.elements[0].position=.235;ra.elements[1].position=.76;ra.elements[0].color=lin(c);ra.elements[1].color=lin(c2)
        link(base,ramp.inputs['Fac']);link(ramp.outputs[0],p.inputs['Base Color'])
        bump=add('Bump',-320,-165);bump.inputs['Strength'].default_value=.38;bump.inputs['Distance'].default_value=dist
        link(tex(-685,-140,freq,vec),bump.inputs['Height']);link(bump.outputs[0],p.inputs['Normal'])
    return a
def glass(n,c,fac=.08,tint='f6faf8',rough=.075):
    a=material(n,c,rough,.88);nd=a.node_tree.nodes; lk=a.node_tree.links.new
    def add(ty,x,y):
        k=nd.new('ShaderNode'+ty);k.location=x,y;return k
    a.diffuse_color=(*lin(('759399' if fac<.1 else '6d888e') if c!='84b7ad' else '449788')[:3],.32)
    p=nd.get('Principled BSDF');p.location=(-200,-80)
    trans=add('BsdfTransparent',-220,90);trans.inputs[0].default_value=lin(tint)
    mix=add('MixShader',140,90);fr=add('Fresnel',-610,470);fr.inputs[0].default_value=1.46
    mad=add('Math',-360,500);mad.operation='MULTIPLY_ADD';mad.inputs[1].default_value=1-fac;mad.inputs[2].default_value=fac
    lk(fr.outputs[0],mad.inputs[0]);geo=nd.new('ShaderNodeNewGeometry');geo.location=(-725,850)
    face=add('Math',-136,566);face.operation='SUBTRACT';face.inputs[0].default_value=1;lk(geo.outputs['Backfacing'],face.inputs[1])
    mf=add('Math',44,445);mf.operation='MULTIPLY';lk(mad.outputs[0],mf.inputs[0]);lk(face.outputs[0],mf.inputs[1]);lk(mf.outputs[0],mix.inputs[0]);lk(trans.outputs[0],mix.inputs[1]);lk(p.outputs[0],mix.inputs[2])
    nd.get('Material Output').location=(450,90);lk(mix.outputs[0],nd.get('Material Output').inputs[0])
    return a
bricks=[material('01  Solo-cimento | terracota %02d • resina acetinada'%(k+1),a,.53,.0,(b,8,.001,155),.18) for k,(a,b) in enumerate([('ac684c','cd9777'),('ba785d','e0a88b'),('ae6952','d99673'),('bb7961','cf906f'),('a35c42','c58c70'),('b97859','daa884'),('b07053','d29277')])]
joint=material('01  Encaixe fino | sombra da junta','734836',.82)
steel=material('02  Aço aparente | preto fosco','24272b',.47,.53,('333436',9,.0002,120))
frame=material('02  Alumínio preto | caixilho','171c20',.36,.65)
dark=material('02  Grafite | telha sanduíche','373e46',.47,.68,('4e5156',6,.0004,80))
silver=material('02  Alumínio natural | escovado','bac2c3',.29,.75)
inox=material('02  Inox | acetinado','929ba2',.24,.8)
brass=material('02  Latão | puxadores','c7965e',.34,.66)
con=material('03  Concreto armado | aparente','918f88',.78,0,('c7c3bb',2.8,.002,69))
stone=material('03  Pedra | oficina','696660',.79,0,('aaa797',4,.007,30))
pol=material('03  Concreto polido | laje','aaa59c',.29,0,('d1cac0',1,.00055,58),.13)
anti=material('03  Concreto vassourado | exterior','aaa59b',.8,0,('d2cbbd',3,.002,68))
micro=material('04  Microcimento | PU cinza claro','c3c0b9',.37,0,('deddd8',2.6,.00032,95),.21)
wet=material('04  Microcimento | antiderrapante','bbb8b1',.73,0,('d6d4cc',2.6,.00125,76))
clear=glass('05  Laminado | incolor','e3f4f2',.022,'fafdfa')
solar=glass('05  Laminado | controle solar','bdced3',.087,'eaf3f4')
mirror=glass('05  Refletivo | banho da suíte','b5cbd0',.49,'dce6eb')
water=glass('05  Água | lago','84b7ad',.16,'85b9ae',.145)
milk=glass('05  Policarbonato | leitoso','e6efeb',.35,'eef6f5',.43)
pv=material('06  Silício | células fotovoltaicas','132439',.24,.5,('223a56',5,.00012,120),.35)
grid=material('06  Barramento | prata azulada','75879a',.41,.54)
absorb=material('06  Coletor solar térmico','20303a',.26,.56)
wood=material('07  Freijó | veios verticais','875233',.4,0,('d79c62',3,.0006,35,(8,9,.57)),.19)
oak=material('07  Carvalho | marcenaria','9c6744',.41,0,('e4b782',3,.0005,25,(.6,9,7)),.11)
deck=material('07  Cumaru | deck','744128',.51,0,('bf8656',2,.001,45,(1,13,7)))
linen=material('08  Linho cru','beb3a1',.83,0,('e6dccb',9,.00084,210))
white=material('08  Percal','f4f0e6',.75)
sage=material('08  Sarja | sálvia','748576',.8,0,('93a18e',8,.00085,140))
ochre=material('08  Couro | conhaque','af5f37',.46)
slate=material('08  Sarja | ardósia','455760',.82)
cer=material('09  Louça | branco quente','f7f5ed',.22,0,None,.3)
gran=material('09  Granito | São Gabriel','242727',.31,0,('515351',80,.0006,98))
light=material('09  LED | 3000 K','ffdfad',.26,glow=5)
off=material('09  Vidro preto','121722',.18,.31)
red=material('09  Rede quente','ae5435',.46,.4)
cold=material('09  Rede fria','366986',.51,.42)
grass=material('10  Gramado','526538',.96,0,('9eaa61',.58,.035,85))
soil=material('10  Terra | substrato','503425',.92,0,('836248',9,.017,31))
gravel=material('10  Saibro | acesso','af9272',.97,0,('ddc9a4',20,.012,85))
bark=material('10  Casca | pomar','483523',.9,0,('83745b',6,.012,29,(3,3,.7)))
leaves=[material('10  Folha | %02d'%i,c,.69) for i,c in enumerate(('3d562d','587035','769249','889d43','415e39','94aa54','667c35','345234','acc263','849455'))]
rocks=[material('10  Seixo | %02d'%i,c,.8,0,('958772',7,.008,68)) for i,c in enumerate(('61574d','c9bfb0','96806a','4a4945','b1a48d'))]
def V(v):return Vector((v[0],-v[1],v[2]))
def obj(n,data,pos=(0,0,0),parent=None):
    o=bpy.data.objects.new(n,data); (parent or C).objects.link(o);o.location=V(pos);return o
def mesh(n,vs,fs,ma,idx=None,bev=0,smooth=False,origin=None):
    if not vs:return
    if origin is None:origin=tuple((min(k)+max(k))/2 for k in zip(*vs))
    x,y,z=origin;d=bpy.data.meshes.new(n)
    d.from_pydata([(a-x,y-b,c-z) for a,b,c in vs],[],[f[::-1] for f in fs]);d.update()
    if not isinstance(ma,(list,tuple)):ma=[ma]
    for m in ma:d.materials.append(m)
    if idx is not None:d.polygons.foreach_set('material_index',idx)
    if smooth:d.polygons.foreach_set('use_smooth',[True]*len(fs))
    o=obj(n,d,origin)
    if bev:
        mod=o.modifiers.new('Arestas • raio real','BEVEL');mod.width=bev;mod.segments=3 if bev>.012 else 2;mod.harden_normals=True
    return o
ff=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
class Batch:
    def __init__(s):s.v=[];s.f=[];s.i=[]
    def add(s,vs,fs,k=0):
        a=len(s.v);s.v.extend(vs);s.f.extend([tuple(i+a for i in f) for f in fs]);s.i.extend([k]*len(fs))
    def box(s,x,X,y,Y,z,Z,k=0):
        v=[(a,b,(h(a,b) if callable(h) else h)) for h in (z,Z) for a,b in ((x,y),(X,y),(X,Y),(x,Y))]
        s.add(v,ff,k)
    def end(s,n,m,b=0,smooth=False,origin=None):return mesh(n,s.v,s.f,m,s.i,b,smooth,origin)
def box(n,m,x,X,y,Y,z,Z,b=0):
    a=Batch();a.box(x,X,y,Y,z,Z);return a.end(n,m,b)
def cb(n,m,x,y,z,dx,dy,dz,b=0):
    return box(n,m,x-dx*.5,x+dx*.5,y-dy*.5,y+dy*.5,z-dz*.5,z+dz*.5,b)
def rodgeo(a,p,q,r,R=None,segs=12,mat=0):
    d=Vector(q)-Vector(p);u=d.orthogonal().normalized();v=d.normalized().cross(u)
    pts=[tuple(Vector(o)+rr*(u*cos(i*2*pi/segs)+v*sin(i*2*pi/segs))) for o,rr in ((p,r),(q,r if R==None else R)) for i in range(segs)]
    a.add(pts,[tuple(reversed(range(segs))),tuple(range(segs,2*segs))]+[(i,(i+1)%segs,(i+1)%segs+segs,i+segs) for i in range(segs)],mat)
def rod(n,m,p,q,r,R=None,k=16):
    a=Batch();rodgeo(a,p,q,r,R,k);return a.end(n,m)
def cyl(n,m,x,y,z,h,r,R=None,k=32):return rod(n,m,(x,y,z),(x,y,z+h),r,R,k)
def orb(n,m,x,y,z,rx,ry,rz,jitter=0,k=14):
    a=Batch();l=8
    for j in range(l+1):
        v=pi*(j/l-.5)
        for i in range(k):
            u=i*2*pi/k; t=1+U(-jitter,jitter)
            a.v.append((x+t*rx*cos(v)*cos(u),y+t*ry*cos(v)*sin(u),z+t*rz*sin(v)))
    for j in range(l):
        for i in range(k):
            p=j*k+i;q=j*k+(i+1)%k;a.f.append((p,q,q+k,p+k));a.i.append(0)
    return a.end(n,m,smooth=True)
def h(y):return 5.5+(10.05-y)*.1763
def roof(off=0):return lambda x,y:h(y)+off
def plane(n,m,pts):return mesh(n,pts,[tuple(range(len(pts)))],m)
def ln(n,m,p,q,r=.014):return rod(n,m,p,q,r,k=10)
def rail(x,y,X,Y,z=0,H=1.08):
    l=math.hypot(X-x,Y-y);v=ceil(l/1.23)
    for i in range(v+1):
        a=x+(X-x)*i/v;b=y+(Y-y)*i/v
        cb('Montante • guarda-corpo',steel,a,b,z+H/2,.036,.036,H)
        if i<v:cb('Guarda-corpo • laminado',clear,a+(X-x)/v/2,b+(Y-y)/v/2,z+H/2,max(.016,abs(X-x)/v-.04),max(.016,abs(Y-y)/v-.04),H-.09)
    cb('Corrimão • perfil superior',frame,(x+X)/2,(y+Y)/2,z+H,max(.055,abs(x-X)),max(.055,abs(y-Y)),.042,.007)
def note(txt):print('CASA',round(time.time()-t0,2),len(bpy.data.objects),txt,flush=True)
note('Materiais')
def parts(a,b,z,H,ops):
    edges=sorted({a,b,*[v for op in ops for v in op[:2] if a<v<b]})
    for i,j in zip(edges,edges[1:]):
        lo=z
        for l,r,u,v,*_ in sorted(ops,key=lambda o:o[2]):
            if l<(i+j)/2<r:
                if u>lo+.00001:yield i,j,lo,u
                lo=max(lo,v)
        if callable(H) or H>lo+.00001:yield i,j,lo,H
def span(D,x,X,y,Y):
    return (x,X,y,Y) if D=='X' else (y,Y,x,X)
def furos(batch,ax,x,X,t,d,z,Z,k):
    # Peças da última fiada. Dois vazados verticais no módulo inteiro.
    f=2 if X-x>.17 else 1
    for j in range(f):
        v=(X-x)/f;c=x+v*(j+.5)
        a,b=(c,t) if ax=='X' else (t,c)
        rx,ry=(v*.5,d*.5) if ax=='X' else (d*.5,v*.5)
        n=16;r=min(.034,rx*.67,ry*.67);vs=[];fs=[]
        for zz in (z,Z):
            for l in (0,1):
                for i in range(n):
                    u=cos(pi*2*i/n);vv=sin(pi*2*i/n)
                    sc=1/max(abs(u),abs(vv))
                    vs.append((a+u*(r if l else rx*sc),b+vv*(r if l else ry*sc),zz))
        for i in range(n):
            p=(i+1)%n
            fs.extend([(i,p,2*n+p,2*n+i),(n+p,n+i,3*n+i,3*n+p),(2*n+i,2*n+p,3*n+p,3*n+i),(i,n+i,n+p,p)])
        batch.add(vs,fs,k)
def wall(n,D,t,a,b,z,H,ops=(),mat=None,d=.15):
    core=Batch();blocks=Batch()
    for i,j,lo,hi in parts(a,b,z,H,ops):
        f=.004 if not mat else 0
        cap=not mat and not callable(hi) and hi==H and hi-lo>.074
        bottom=z+floor((hi-z)*16-.0001)/16 if cap else 0
        core.box(*span(D,i,j,t-d/2+f,t+d/2-f),lo,bottom if cap else hi)
        if mat:continue
        Hmax=max(hi(*q) for q in [(i,t),(j,t)] if D=='X') if callable(hi) and D=='X' else (hi(t,i) if callable(hi) else hi)
        for row in range(floor((lo-z)*16+.000001),ceil((Hmax-z)*16-.00001)):
            u=max(lo,z+row/16)+.0019;v=z+(row+1)/16-.0019
            if not callable(hi):v=min(hi-.0019,v)
            if v-u<.002:continue
            sh=(row%2)*.125
            for k in range(floor((i-sh)*4+.000001),ceil((j-sh)*4-.000001)):
                x=max(i,k*.25+sh)+.00185;X=min(j,k*.25+sh+.25)-.00185
                if X-x<.002:continue
                A,B1,E,F=span(D,x,X,t-d/2,t+d/2)
                V1=v
                if callable(hi):
                    if hi(A,E)<u+.001:continue
                    if hi(B1,F)<v:V1=lambda aa,bb:max(u+.00015,min(v,hi(aa,bb)-.0004))
                idx=random.randrange(len(bricks))
                if cap and abs(u-bottom)<.003 and X-x>.047:furos(blocks,D,x,X,t,d,u,V1,idx)
                else:blocks.box(A,B1,E,F,u,V1,idx)
    core.end(n+' | '+('maciço' if mat else 'junta'),mat or joint)
    if not mat:
        o=blocks.end(n+' | fiadas 25 × 6,25',bricks)
        if o:o['Módulo']='solo-cimento 25 × 12,5 × 6,25 cm | vedação nominal 15 cm'
def strip(n,m,D,t,a,b,z,Z,d=.045,bev=0):return box(n,m,*span(D,a,b,t-d/2,t+d/2),z,Z,bev)
def window(n,D,t,a,b,z,Z,num=1,m=clear,bar=.047):
    bt=Batch()
    for u in (z,Z-bar):bt.box(*span(D,a,b,t-.042,t+.042),u,u+bar)
    for k in range(num+1):
        i=a+bar/2+(b-a-bar)*k/num
        bt.box(*span(D,i-bar/2,i+bar/2,t-.043,t+.043),z+bar,Z-bar)
    bt.end(n+' | perfis',frame,.003)
    strip(n+' | vidro',m,D,t,a+bar,b-bar,z+bar,Z-bar,.012)
    if num>1:
        for k in range(1,num):
            i=a+bar/2+(b-a-bar)*k/num
            strip('Fecho',inox,D,t+.055,i-.009,i+.009,z+(Z-z)*.41,z+(Z-z)*.54,.021,.004)
def door(n,D,t,a,b,z=0,Z=2.15,m=wood,slide=False):
    k=.038;u=Batch()
    for x in (a,b-k):u.box(*span(D,x,x+k,t-.088,t+.088),z,z+Z)
    u.box(*span(D,a+k,b-k,t-.088,t+.088),z+Z-k,z+Z)
    u.end(n+' | batente',frame,.003)
    count=2 if b-a>1.3 else 1
    for i in range(count):
        l=a+k+i*(b-a-2*k)/count;r=l+(b-a-2*k)/count
        v=t+(.024 if slide and i else -.023 if slide else 0)
        strip(n+' | folha',m,D,v,l+.004,r-.004,z+.009,z+Z-k-.004,.043,.004)
        q=r-.086 if i==0 else l+.086
        for s in (-1,1):
            strip(n+' | puxador',brass,D,v+s*.041,q-.012,q+.012,z+.91,z+1.16,.035,.007)
    if slide:strip(n+' | trilho',inox,D,t,a,b,z+Z-.05,z+Z,.108,.003)
def facade(n,D,t,a,b,z,H,ops,d=.15,mat=None):
    wall(n,D,t,a,b,z,H,ops,mat,d)
    for l,r,u,v,*flags in ops:
        if flags and flags[0]=='skip':continue
        window(n,D,t,l,r,u,v,*flags)
def cove(n,orig,v1,v2,path,r=.05):
    pts=[];faces=[]
    for i in range(13):
        th=i*pi/24
        p=Vector(orig)+Vector(v1)*(r-r*cos(th))+Vector(v2)*(r-r*sin(th))
        pts.extend([tuple(p),tuple(p+Vector(path))])
        if i:faces.append((2*i-2,2*i-1,2*i+1,2*i))
    mesh(n+' | R50 mm',pts,faces,micro,smooth=True)
def wetface(n,D,t,s,a,b,z,H,ops=()):
    for i,j,u,v in parts(a,b,z,H,ops):
        strip(n+' | reboco e microcimento',micro,D,t+s*.007,i,j,u,v,.014)
        if u==z:
            orig=(i,t+s*.014,z+.004) if D=='X' else (t+s*.014,i,z+.004)
            cove(n+' | meia-cana',orig,(0,s,0) if D=='X' else (s,0,0),(0,0,1),(j-i,0,0) if D=='X' else (0,j-i,0))
def room(n,x,X,y,Y,z,H,ops=None):
    ops=ops or {}
    box(n+' | piso monolítico',micro,x,X,y,Y,z,z+.004)
    for a,i,j in [(x,1,'e'),(X,-1,'w')]:
        wetface(n,'Y',a,i,y,Y,z,H,ops.get(j,[]))
        for b,k in [(y,1),(Y,-1)]:
            top=H(a,b) if callable(H) else H
            cove(n+' | canto vertical',(a+i*.014,b+k*.014,z+.004),(i,0,0),(0,k,0),(0,0,top-z-.008))
    for a,i,j in [(y,1,'s'),(Y,-1,'n')]:wetface(n,'X',a,i,x,X,z,H,ops.get(j,[]))
def part(n,D,t,a,b,z,H,openings=(),mat=None,d=.15):
    ops=[(l,r,z,z+2.15) for l,r,*_ in openings]
    wall(n,D,t,a,b,z,H,ops,mat,d)
    for l,r,*f in openings:door(n,D,t,l,r,z,2.15,*f)
    return ops
def slab(n,z,d,m):
    for x,X,y,Y in [(-.15,4.65,-.15,3.40),(6.95,11.85,-.15,3.40),(4.65,6.95,-.15,0),(-.15,11.85,3.4,10.05 if z else 17.35)]:
        box(n,m,x,X,y,Y,z-d,z)
def stairs(z):
    box('Patamar • 1,10 m',pol,4.65,6.95,0,1.1,z+1.41,z+1.56,.009)
    for side in (0,1):
        x=4.65+1.2*side;ct=9 if side==0 else 8
        for j in range(ct):
            a=1.1+2.30*j/ct;b=1.1+2.30*(j+1)/ct
            top=z+1.56+(j+1)*1.39/ct if side else z+1.56-j*1.56/ct
            box('Degrau • U',oak,x+.01,x+1.09,a,b,top-.056,top,.005)
            box('Espelho • U',steel,x+.024,x+1.076,(a if side else b)-.021,(a if side else b),top-.188,top-.056)
        p=z+1.56;q=z+2.95 if side else z
        for f in [.12,.98]:rod('Longarina',steel,(x+f,1.08,p-.13),(x+f,3.42,q-.13),.065,k=8)
        f=x+.04 if side else x+1.06
        for j in range(5):
            v=j/4
            cyl('Balaústre',frame,f,1.1+v*2.30,p+(q-p)*v,.94,.019,k=10)
        ln('Corrimão | U',wood,(f,1.10,p+.94),(f,3.40,q+.94),.032)
zM=2.95;zB=-2.95;H=roof();top=2.75
col('T 01   •   Laje e escada',T)
slab('Laje do térreo | polido',0,.22,pol)
stairs(0)
col('T 02   •   Fachadas e caixilhos',T)
E=[(.4,.90,1.52,2.28),(1.95,2.8,.72,2.35),(6.3,7.2,0,2.15,'skip'),(8.2,9.4,1.1,2.3,2)]
W=[(.3,1.1,.85,2.35),(3.25,4.1,.85,2.35),(5.75,7.05,.85,2.35,2),(8.40,9.40,1.56,2.3)]
facade('Leste • cozinha e Q1','Y',-.075,-.15,10.05,0,zM,E)
facade('Oeste • quartos','Y',11.775,-.15,10.05,0,zM,W)
S=[(2.9,4.1,1.42,2.27,2),(8.2,9.6,.98,2.27,2)]
facade('Sul • fundos','X',-.075,0,11.7,0,zM,S)
door('Serviço • gourmet','Y',-.075,6.3,7.2)
for t in (-.075,11.775):
    facade('Salão • correr','Y',t,10.05,17.35,0,H,[(11,14,0,2.85,3,solar),(14.6,16.6,.28,2.85,2,solar)])
    for y in (10.25,14.3,17.20):cb('Pilar | salão',steel,t,y,h(y)/2,.18,.18,h(y),.005)
wall('Norte • bandeira de tijolos','X',17.275,0,11.7,0,H,[(.15,11.55,0,3)])
for a,b,k in [(.15,4.35,3),(5.47,11.55,4)]:window('Norte • pano de vidro','X',17.275,a,b,0,3,k,solar,.06)
door('Acesso • freijó','X',17.275,4.35,5.47,0,2.57)
window('Bandeira da porta','X',17.275,4.35,5.47,2.57,3,1,solar)
for i in range(9):
    cb('Friso • porta de entrada',deck,4.46+.111*i,17.298,1.27,.004,.004,2.5)
cyl('Puxador • entrada',brass,5.28,17.36,.63,1.37,.018)
for u in (.66,1.97):ln('Suporte',brass,(5.28,17.30,u),(5.28,17.36,u),.014)
for x in (.07,4.31,5.52,8.51,11.63):
    cb('Norte • pilar metálico',steel,x,17.27,h(17.27)*.5,.138,.197,h(17.27),.004)
box('Norte • viga de borda',steel,-.16,11.86,17.155,17.38,2.97,3.16,.005)
col('T 03   •   Q1, cozinha e circulação',T)
q1=part('Q1 • banho e closet','X',1.875,0,4.50,0,top,[(.95,1.65),(2.75,4.30,wood,True)])
part('Q1 • divisória','Y',2.475,0,1.8,0,top)
part('Q1 • cozinha','X',5.275,0,4.5,0,top)
qe=part('Ala leste • corredor','Y',4.575,0,10.05,0,top,[(4.3,5.1),(6.95,7.75)])
part('Salão • cozinha','X',10.125,0,4.65,0,2.95)
part('Ala oeste • corredor','Y',7.025,0,10.05,0,top,[(3.45,4.25),(4.6,5.4)])
part('Q2 e Q3','X',4.375,7.1,11.7,0,top)
part('Q3 • banhos','X',7.825,7.1,11.7,0,top)
col('T 04   •   Banheiros A e revestimentos',T)
part('Sociais • A','Y',9.375,7.90,10.05,0,top)
sn=part('Sociais • acesso pelo salão','X',10.125,6.95,11.70,0,2.95,[(8.35,9.15),(9.65,10.45)])
room('Q1 • banho',0,2.40,0,1.80,0,top,dict(n=q1,e=E))
room('Cozinha e despensa',0,4.50,5.35,10.05,0,top,dict(w=qe,e=E))
room('Social • M',7.10,9.30,7.90,10.05,0,top,dict(n=sn))
room('Social • F',9.45,11.70,7.90,10.05,0,top,dict(n=sn,w=W))
col('T 05   •   Varanda e gourmet',T)
box('Varanda • concreto',anti,-.15,5.45,17.35,19.35,-.20,0,.01)
rail(5.49,17.38,5.49,19.43)
box('Gourmet • concreto',anti,-3.85,-.15,-.95,10.2,-.18,0,.006)
box('Lavanderia • piso',wet,-3.85,-.15,0,4.4,0,.004)
wetface('Lavanderia','Y',-.15,-1,0,4.4,0,2.88,E)
for y in (-.85,2.85,6.55,10.10):
    cb('Gourmet • coluna',steel,-3.72,y,1.355,.14,.14,2.71,.004)
    box('Gourmet • travessa',steel,-3.88,-.15,y-.049,y+.049,lambda a,b:2.70+.055*(a+.15),lambda a,b:2.89+.055*(a+.15),.004)
box('Gourmet • viga de borda',steel,-3.80,-3.64,-.97,10.22,2.5,2.70,.004)
note('Térreo')
col('M 01   •   Steel deck e vigas aparentes',M)
slab('Steel deck • concreto polido',zM,.20,pol)
for x in (0,4.575,7.025,11.7):
    box('Viga • alma',steel,x-.032,x+.032,0,10.05,2.54,2.75)
    for z in (2.54,2.73):box('Viga • mesa',steel,x-.104,x+.104,0,10.05,z,z+.02)
for y in (3.47,6.08,9.96):
    box('Viga secundária',steel,0,11.7,y-.069,y+.069,2.59,2.75)
rib=Batch()
for i in range(58):
    x=.03+.202*i
    rib.box(x,x+.068,3.4 if 4.6<x<6.95 else 0,10.05,2.717,2.75)
rib.end('Fôrma colaborante • nervuras',dark)
col('M 02   •   Suíte e galeria',M)
Em=[(.3,2.6,3.36,5.98,2,mirror),(6.9,7.55,3.66,5.38),(8,9.60,3.66,5.38,2)]
Sm=[(3.55,4.35,4.6,5.48)]
facade('Suíte • leste','Y',-.075,-.15,10.05,zM,H,Em)
facade('Oeste • vídeo e galeria','Y',11.775,-.15,10.05,zM,H,[(1,1.8,4.45,5.32),(6.45,7.25,4.6,5.25),(8,9.6,3.7,5.35,2)])
facade('Fundos • sul','X',-.075,0,11.70,zM,H,Sm)
part('Suíte • parede para salão','X',10.125,0,4.65,zM,H)
part('Suíte • acesso pela galeria','Y',4.575,0,10.05,zM,H,[(8.9,9.75)])
doorMz=part('Banho • closet','X',3.675,0,4.5,zM,H,[(3.60,4.4,wood,True)])
part('Closet • quarto','X',6.075,0,4.5,zM,H,[(3.65,4.45,wood,True)])
rail(4.65,10.018,11.7,10.018,zM)
rail(4.65,3.44,5.79,3.44,zM)
col('M 03   •   Vídeo, rouparia e lavabo',M)
av=part('Vídeo • acesso','Y',7.025,0,7.75,zM,H,[(4.6,5.45),(6.45,7.2)])
part('Vídeo • lavabo','X',5.975,7.1,11.70,zM,H)
part('Lavabo • rouparia','Y',8.825,6.05,7.60,zM,H)
part('Galeria • rouparia','X',7.675,7.10,11.7,zM,H,[(9.6,10.45)])
room('Lavabo',7.1,8.75,6.05,7.6,zM,H,dict(e=av))
col('M 04   •   Banho master e sanitário',M)
room('Banho master',0,4.5,0,3.6,zM,H,dict(e=Em,n=doorMz,s=Sm))
part('Nicho sanitário','Y',3.275,.014,1.75,zM,H,mat=micro)
part('Nicho sanitário • porta','X',1.675,3.35,4.485,zM,H,[(3.50,4.3,wood,True)],micro)
for a,b in ((0,1.05),(2.15,3.2)):
    strip('Banho • vidro fixo',clear,'X',1.35,a,b,2.96,5.1,.015)
    strip('Banho • perfil',inox,'X',1.35,a,b,2.96,2.99,.021)
box('Ralo linear',inox,.045,3.15,1.19,1.25,2.954,2.96)
box('Fenda • ralo',frame,.075,3.12,1.211,1.229,2.96,2.962)
note('Mezanino')
col('S 01   •   Contenção e laje',B)
box('Subsolo • concreto armado',con,-.3,12,-.3,17.35,-3.23,-2.978)
box('Piso polido',pol,-.3,12,-.3,17.35,-2.978,zB)
facade('Arrimo • fundos','X',-.15,0,11.7,zB,-.22,[(.5,4.1,-2.15,-.75,'skip'),(7.6,11,-1.34,-.55,4)],.30,con)
window('Visor submerso • 3,60 × 1,40','X',-.26,.5,4.1,-2.15,-.75,1,clear,.057)
strip('Visor • lâmina interna',clear,'X',-.19,.52,4.08,-2.13,-.77,.031)
facade('Arrimo • leste','Y',-.15,-.30,17.35,zB,-.22,[],.30,con)
facade('Arrimo • oeste','Y',11.85,-.3,17.35,zB,-.22,[(.8,4.4,-1.33,-.52,4),(6,9.4,-1.33,-.52,4)],.3,con)
wall('Arrimo • garagem','X',17.275,0,11.7,zB,-.22,[(5.6,11.70,zB,-.54)],con,.15)
a=Batch()
for i in range(31):a.box(5.60,11.70,17.24,17.305,-2.94+.0774*i,-2.88+.0774*i)
for x in (5.61,7.12,8.65,10.18,11.68):a.box(x-.019,x+.019,17.21,17.245,-2.95,-.54)
a.end('Portão • venezianas ventiladas',steel,.004)
col('S 02   •   Oficina, escritório e depósito',B)
stairs(zB)
part('Técnica • escritório','X',5.525,0,4.50,zB,-.22,mat=con)
part('Escada • escritório','Y',4.575,0,3.4,zB,-.22,mat=con)
window('Divisória de correr • escritório','Y',4.575,3.40,5.45,zB,-.22,2,clear,.048)
strip('Puxador • escritório',frame,'Y',4.51,4.28,4.303,-2.18,-1.64,.04,.006)
part('Oficina • técnica','Y',4.575,5.45,10.05,zB,-.22,mat=con)
part('Depósito • escada','Y',7.025,0,5.35,zB,-.22,mat=con)
part('Depósito • oficina','X',5.275,7.1,11.7,zB,-.22,[(7.6,8.45)],con)
wall('Pedra • oficina','X',10.20,0,11.70,zB,-.22,[(1,1.9,zB,-.8),(5.6,9.6,zB,-.56)],stone,.30)
door('Casa técnica • garagem','X',10.20,1,1.90,zB,2.15,steel)
box('Trilho | vão de 4 m',steel,3.55,11.66,10.355,10.46,-.55,-.46)
for x in (3.76,9.44):
    box('Oficina • folha recolhida 2 m',dark,x,x+2,10.365,10.42,-2.945,-.54,.01)
    for j in range(11):cb('Nervura da porta',steel,x+.1+.18*j,10.427,-1.75,.025,.022,2.33)
for x in (5.63,8.65,11.65):box('Vaga | pintura de piso',white,x-.026,x+.026,11.75,17,-2.95,-2.947)
for x in (7.12,10.17):
    cb('Balizador',gran,x,12.21,-2.88,1.68,.17,.135,.024)
    for dx in (-.56,.56):cb('Faixa',ochre,x+dx,12.21,-2.811,.31,.14,.004)
col('S 03   •   Infraestrutura aparente',B)
for x,y,z,dx,dy,dz,n,m in [(.21,6.6,-1.58,.36,1.15,.97,'Inversor',cer),(.24,8.29,-2.12,.44,1.52,1.5,'Bateria',slate),(3.4,5.36,-1.4,1.24,.16,.86,'QDG',inox),(11.59,13.56,-1.6,.215,.48,.54,'Carregador EV',white),(.142,.85,-.74,.27,1.07,.34,'Split',cer)]:
    cb(n,m,x,y,z,dx,dy,dz,.028)
    cb(n+' | painel',off,x+dx/2 if x<1 else x-dx/2,y,z,.03,dy*.64,.086,.009)
for k in range(2):
    y=9.0+k*.44
    box('Duto | ventilação técnica',inox,-.11,.15,y,y+.24,-2.54 if k else -.56,-.25)
for i,x in enumerate((.9,4.22,7.58)):
    a=Batch()
    for j in range(2):a.box(x+j*.33,x+j*.33+.035,.21,16.76,-.48,-.4)
    for j in range(76):a.box(x,x+.36,.24+j*.218,.25+j*.218,-.48,-.459)
    for y in (1.8,4.8,7.8,10.7,13.7,16.5):
        for k in (0,.34):a.box(x+k,x+k+.014,y,y+.014,-.48,-.21)
    a.end('Eletrocalha • suspensa',inox)
    for j,m in enumerate((frame,frame,dark,ochre)):ln('Cabo',m,(x+.07+j*.061,.22,-.445),(x+.07+j*.061,16.76,-.445),.013)
for i,m in enumerate((red,cold,con)):
    x=3.6+i*.18
    ln('Tubulação aparente',m,(x,.27,-.625),(x,10.71,-.625),.032 if i<2 else .053)
    ln('Ramal',m,(x,9.22+i*.17,-.625),(11.22,9.22+i*.17,-.625),.032 if i<2 else .053)
for y in (11.8,14.38,16.98):
    box('Viga | garagem',steel,0,11.70,y-.082,y+.082,-.56,-.22,.005)
for x in (1.9,6.91,10.18):
    for y in (6.09,11.1,14.86):
        cb('Linear | garagem',frame,x,y,-.52,1.54,.094,.065,.012)
        cb('Difusor',light,x,y,-.555,1.48,.075,.008)
note('Subsolo')
col('C 01   •   Telha metálica e lanternins',R)
skys=[(3,4.15,12.25,16.85),(7.8,8.95,12.25,16.85),(1.8,2.7,.8,1.95),(.65,1.45,3.95,4.85)]
def runY(x):
    a=-.76
    for i,j,u,v in skys:
        if i<=x<=j:
            yield a,u
            a=v
    yield a,19.5
for a,b,y,Y in parts(-.65,12.35,-.76,19.5,skys):
    box('Telha sanduíche | 10°',dark,a,b,y,Y,H,roof(.108))
for i,(x,X,y,Y) in enumerate(skys):
    box('Faixa translúcida' if i<2 else 'Claraboia da suíte',milk if i<2 else clear,x,X,y,Y,roof(.072),roof(.112))
    f=Batch()
    for a in (x,X):f.box(a-.029,a+.029,y-.028,Y+.028,roof(-.01),roof(.156))
    for b in (y,Y):f.box(x,X,b-.025,b+.025,roof(-.01),roof(.156))
    if i<2:
        f.box(x,X,(Y+y)/2-.024,(Y+y)/2+.024,H,roof(.14))
        for j in range(1,6):box('Onda translúcida',milk,x+j*.188,x+j*.188+.018,y,Y,roof(.11),roof(.128))
    f.end('Rufo • luz zenital',frame,.004)
ribs=Batch()
for i in range(66):
    x=-.65+i*.2
    for a,b in runY(x):ribs.box(x-.014,x+.014,a,b,roof(.107),roof(.14))
ribs.end('Nervuras longitudinais • 20 cm',dark,.003)
for x in (-.64,12.34):
    box('Testeira lateral',steel,x-.042,x+.042,-.78,19.54,roof(-.092),roof(.154),.006)
for y in (-.745,19.48):
    box('Testeira • beiral',steel,-.68,12.38,y-.04,y+.04,roof(-.084),roof(.138),.005)
for x in (-.07,4.31,5.52,11.77):
    box('Terça | aço',steel,x-.064,x+.064,-.72,19.49,roof(-.156),H,.003)
for y in (-.07,3.62,6.09,10.09,11.94,17.21,19.18):
    box('Viga transversal • cobertura',steel,-.58,12.28,y-.063,y+.063,roof(-.204),H,.004)
for x in (.02,5.34,11.77):
    cb('Pilar • beiral',steel,x,19.19,h(19.19)/2,.153,.153,h(19.19),.005)
    cb('Chapa de apoio',frame,x,19.19,.021,.21,.21,.042,.004)
box('Calha norte',dark,-.66,12.36,19.51,19.7,h(19.5)-.022,h(19.5)+.008)
box('Calha norte • aba',dark,-.66,12.36,19.67,19.7,h(19.5),h(19.5)+.124)
for x in (-.115,11.91):
    cyl('Condutor pluvial',steel,x,19.26,-.145,h(19.5)-.045,.054)
    ln('Curva • pluvial',steel,(x,19.26,h(19.5)-.22),(x,19.61,h(19.5)),.054)
gourmetRoof=col('C 02   •   Cobertura da área gourmet',R)
def gplane(off):return lambda a,b:2.89+.055*(a+.15)+off
box('Gourmet • telha leve',dark,-4.04,-.15,-1.15,10.39,gplane(0),gplane(.085))
box('Gourmet • testeira',steel,-4.07,-4.0,-1.15,10.4,2.59,2.792,.006)
gt=Batch()
for j in range(54):gt.box(-4.02,-.15,-1.1+j*.215,-1.073+j*.215,gplane(.085),gplane(.11))
gt.end('Gourmet • nervuras',dark,.003)
col('C 03   •   51 módulos fotovoltaicos',R)
panels=[]
for j in range(7):
    y=.4+j*2.40;Y=y+2.207
    for k in range(9):
        if (j==0 and k in (1,3,4,5)) or (j==1 and k in (0,3,4,5)) or (j>=5 and k in (2,6)):continue
        x=.25+1.27*k
        if j>=5:x={3:4.22,4:5.41,5:6.6,7:9.04,8:10.31}.get(k,x)
        X=x+1.13
        assert not any(x<b and X>a and y<d and Y>c for a,b,c,d in skys)
        a=Batch()
        a.box(x,X,y,Y,roof(.211),roof(.25),0)
        a.box(x+.018,X-.018,y+.019,Y-.019,roof(.25),roof(.256),1)
        for q in range(1,6):
            xx=x+.018+q*(1.13-.036)/6
            a.box(xx-.002,xx+.002,y+.019,Y-.019,roof(.256),roof(.257),2)
        for q in range(1,13):
            yy=y+.019+q*(2.207-.038)/13
            a.box(x+.018,X-.018,yy-.002,yy+.002,roof(.256),roof(.257),2)
        for q in (y+.32,Y-.32):a.box(x+.024,X-.024,q-.025,q+.025,roof(.128),roof(.211),3)
        p=a.end('FV • %02d   |   600 W'%(len(panels)+1),[silver,pv,grid,steel]);p['Wp']=600
        panels.append(p)
assert len(panels)==51
col('C 04   •   Torre, boiler e aquecimento',R)
box('Torre • base',dark,4.05,7.60,-.75,2.5,roof(.11),7.59)
for x in (4.125,7.525):wall('Torre • lateral','Y',x,-.75,2.50,7.59,9.85)
for y in (-.675,2.425):wall('Torre • frente','X',y,4.20,7.45,7.59,9.85,[(5.18,6.48,8.89,9.46)] if y>0 else [])
for j in range(11):box('Veneziana da torre',steel,5.17,6.49,2.43,2.51,8.89+j*.052,8.928+j*.052)
box('Torre • chapim',dark,3.91,7.74,-.89,2.64,9.85,9.965,.016)
rod('Boiler • 500 L',inox,(4.72,.89,7.99),(6.84,.89,7.99),.333,k=48)
for x in (4.91,6.62):rod('Cinta',frame,(x,.89,7.99),(x+.054,.89,7.99),.343,k=40)
box('Plataforma',steel,4.28,7.32,-.22,2.15,8.365,8.434)
cyl('Reservatório • 1.000 L',cold,5.82,.87,8.44,1.11,.518,.586,48)
cyl('Tampa • caixa',dark,5.82,.87,9.55,.079,.606)
def thermal(off):return lambda a,b:7.635-(b-2.68)*.364+off
for i in range(3):
    x=4.16+i*1.18;X=x+1.026
    box('Coletor solar • moldura',silver,x,X,2.68,4.592,thermal(-.054),thermal(0))
    box('Coletor • absorvedor',absorb,x+.024,X-.024,2.71,4.562,thermal(0),thermal(.009))
    for j in range(15):
        xx=x+.067+j*.064
        ln('Tubo de absorção',inox,(xx,2.72,thermal(.016)(xx,2.72)),(xx,4.55,thermal(.016)(xx,4.55)),.009)
    for xx in (x+.12,X-.12):
        for yy in (2.73,4.53):cb('Suporte 20°',steel,xx,yy,(h(yy)+.1+thermal(0)(xx,yy))/2,.04,.04,thermal(0)(xx,yy)-h(yy)-.1)
for j in range(8):
    x=4.09+j*.49
    cb('Torre | pingadeira',frame,x,2.513,9.813,.049,.038,.075)
for j in range(2):
    ln('Retorno • coletor',red if j else cold,(4.20,2.54+j*2.11,7.632-j*.699),(7.44,2.54+j*2.11,7.632-j*.699),.027)
    ln('Interligação',red if j else cold,(4.20,2.54+j*2.11,7.632-j*.699),(4.20,2.38,7.763),.023)
for i,m in enumerate((red,cold)):
    x=4.78+i*.133
    for z,Z,co in [(zB,-.22,B),(0,zM,T),(zM,h(.11),M),(h(.11),7.98,R)]:
        C=co;cyl('Prumada • água',m,x,.098,z,Z-z,.031)
    ln('Boiler • rede',m,(x,.098,7.98),(x,.89,7.98),.028)
note('Cobertura')
def tab(x,y,z,dx,dy,ht=.76,mt=oak):
    cb('Tampo',mt,x,y,z+ht-.034,dx,dy,.068,.024)
    a=Batch()
    for s in (-1,1):
        for t in (-1,1):
            u=x+s*(dx/2-.09);v=y+t*(dy/2-.09)
            a.box(u-.03,u+.03,v-.03,v+.03,z,z+ht-.06)
    a.end('Pés | mesa',steel,.004)
def chair(x,y,z,dx=0,dy=1):
    cb('Assento',linen,x,y,z+.46,.445,.441,.093,.039)
    cb('Espaldar',wood,x+dx*.203,y+dy*.203,z+.688,.454 if dy else .06,.452 if dx else .06,.308,.028)
    a=Batch()
    for s in (-1,1):
        for t in (-1,1):
            rodgeo(a,(x+s*.186,y+t*.182,z),(x+s*.154,y+t*.153,z+(.69 if (s*dx+t*dy)>0 else .44)),.019,.023,8)
    a.end('Cadeira • pés',wood)
def sofa(x,y,z,l,dx,dy,mat=linen):
    def pad(n,m,u,v,w,a,b,c,r):cb(n,m,x+u*dy+v*dx,y+u*dx+v*dy,z+w,a if dy else b,b if dy else a,c,r)
    pad('Rodapé do sofá',deck,0,0,.115,l-.19,.70,.18,.04)
    pad('Sofá • base',mat,0,0,.24,l,.874,.226,.07)
    for i in (-1,1):pad('Braço',mat,i*(l/2-.09),0,.41,.187,.891,.49,.07)
    k=max(1,int(l/.84));v=(l-.36)/k
    for i in range(k):
        u=-l/2+.18+v*(i+.5)
        pad('Sofá • almofada',mat,u,-.093,.417,v-.01,.715,.188,.082)
        pad('Sofá • encosto',mat,u,.311,.612,v-.012,.246,.61,.096)
    for i in (-1,1):
        if l>1.48:pad('Almofada de linho',sage if i>0 else ochre,i*(l*.5-.437),.102,.655,.425,.192,.441,.094)
def bed(x,y,z,dx,dy,w,l,m):
    def lay(n,mt,u,v,zz,a,b,c,r):cb(n,mt,x+dx*v+dy*u,y+dy*v+dx*u,z+zz,b if dx else a,a if dx else b,c,r)
    lay('Cabeceira',wood,0,.05,.59,w+.17,.09,1.18,.026)
    lay('Estrado',oak,0,l*.5,.174,w+.067,l,.325,.039)
    lay('Colchão',white,0,l*.5+.04,.43,w,l,.249,.098)
    lay('Edredom',linen,0,l*.5+.35,.554,w+.06,l-.53,.154,.062)
    lay('Manta',m,0,l-.31,.65,w+.092,.503,.069,.03)
    for s in ([-1,1] if w>1.1 else [0]):
        lay('Travesseiro',white,s*w*.247,.397,.642,min(.81,w*.456 if w>1.1 else .70),.44,.177,.085)
        if s:
            u=s*(w/2+.294)
            lay('Mesa de cabeceira',oak,u,.309,.251,.45,.46,.494,.021)
            a=x+dx*.30+dy*u;b=y+dy*.30+dx*u
            cyl('Base • luminária',brass,a,b,z+.5,.16,.054)
            orb('Globo • cabeceira',light,a,b,z+.732,.103,.103,.103)
def shelf(x,X,y,Y,z,H=2.30,closed=False):
    D='X' if X-x>Y-y else 'Y';a,b=(x,X) if D=='X' else (y,Y);c,d=(y,Y) if D=='X' else (x,X)
    l=ceil((b-a)/.84);a1=Batch()
    for i in range(l+1):
        u=a+.013+(b-a-.026)*i/l
        a1.box(*span(D,u-.013,u+.013,c,d),z,z+H)
    for i in (0,.24,.55,1.87,H-.025):
        if i+.024<H+.0001:a1.box(x,X,y,Y,z+i,z+i+.024)
    a1.end('Marcenaria • módulos',oak,.003)
    for j in range(l):
        u=a+(b-a)*j/l;v=u+(b-a)/l
        if closed:
            strip('Porta • correr',wood,D,d-.01-(j%2)*.03,u+.005,v-.005,z+.03,z+H-.03,.027,.006)
            strip('Puxador',frame,D,d+.013,v-.078,v-.06,z+.82,z+1.34,.025,.005)
        else:
            strip('Arara | inox',inox,D,(c+d)/2,u,v,z+1.733,z+1.76,.028)
            if not j%2:
                for h0 in (.855,1.17,1.49):box('Prateleira',oak,*span(D,u,v,c,d),z+h0,z+h0+.026)
            else:
                for k in range(6):
                    b0=u+.095+(v-u-.15)*k/6
                    strip('Roupa • closet',pick([white,sage,slate,linen]),D,(c+d)/2,b0,b0+.047,z+U(.72,.95),z+1.70,(d-c)*.78,.016)
def toilet(x,y,z):
    cb('Caixa acoplada',cer,x,y+.119,z+.47,.389,.192,.726,.045)
    orb('Vaso • louça',cer,x,y+.431,z+.252,.204,.285,.194)
    orb('Assento',cer,x,y+.426,z+.432,.203,.273,.037)
    cyl('Acionador',inox,x,y+.11,z+.835,.009,.027)
def vanity(x,y,z,l=.53,b=.56,s=1):
    cb('Gabinete',oak,x,y,z+.51,l,b,.51,.016)
    cb('Bancada',micro,x,y,z+.793,l+.015,b,.064,.013)
    for i in ([x] if l<1.4 else [x-l*.259,x+l*.259]):
        orb('Cuba',cer,i,y,z+.84,.201,.155,.094)
        orb('Cuba • fundo',micro,i,y,z+.902,.164,.121,.034)
        cyl('Torneira',inox,i,y+s*.21,z+.815,.267,.017)
        ln('Bica',inox,(i,y+s*.21,z+1.07),(i,y,z+1.07))
    if l>1.3:cb('Espelho',mirror,x,y+s*.246,z+1.59,l,.028,1.03,.01)
def shower(x,y,z,sg=1):
    cyl('Ducha • coluna',inox,x,y,z+.81,1.411,.021)
    ln('Ducha • braço',inox,(x,y,z+2.21),(x+sg*.229,y,z+2.21),.017)
    cyl('Ducha • espalhador',inox,x+sg*.229,y,z+2.156,.044,.126)
    cyl('Misturador',steel,x,y,z+1.006,.091,.04)
col('T 06   •   Mobiliário | quartos',T)
bed(.02,3.75,0,1,0,1.60,2,sage)
bed(11.68,1.95,0,-1,0,1.4,1.90,ochre)
bed(11.68,5,0,-1,0,.9,1.90,slate)
tab(9.80,7.435,0,1.60,.55);chair(9.8,6.974,0,0,-1)
shelf(2.59,4.42,.025,.50,0);shelf(4.015,4.445,.51,1.766,0)
for a,b in ((.08,3.33),(5.55,7.67)):
    shelf(7.13,7.69,a,b,0,2.38,True)
col('T 07   •   Sanitários',T)
for x,y in [(1.45,.026),(8.75,7.922),(10.05,7.922)]:toilet(x,y,0)
for x,y in [(2.09,1.48),(7.41,9.42),(11.385,9.42)]:vanity(x,y,0)
for x,y,s in [(.07,.51,1),(7.18,8.41,1),(11.62,8.41,-1)]:
    shower(x,y,0,s);u=x+s*.858
    cb('Painel de banho',clear,u,y,1.03,.012,.942,2.052)
col('M 05   •   Mobiliário | suíte',M)
bed(2.065,6.15,zM,0,1,1.93,2.03,sage)
shelf(.03,3.4,3.79,4.35,zM);shelf(.028,.584,4.37,5.436,zM);shelf(.036,3.45,5.46,5.968,zM)
toilet(3.925,.033,zM);vanity(1.75,3.311,zM,2.9,.54)
shower(.07,.68,zM);shower(3.13,.68,zM,-1)
toilet(8.20,6.08,zM);vanity(8.438,7.284,zM)
col('M 06   •   Mobiliário | vídeo e galeria',M)
shelf(8.95,11.62,6.10,6.59,zM)
sofa(9.4,3.875,zM,3.6,0,1,slate)
cb('Tapete | vídeo',sage,9.4,2.68,zM+.008,3.9,2.8,.015,.005)
tab(9.4,2.60,zM,1.4,.6,.386)
cb('Tela | cinema',off,9.4,.073,zM+1.65,3.77,.062,2.12,.026)
for x in (7.38,11.42):
    cb('Caixa acústica',frame,x,.26,zM+.68,.252,.323,1.35,.012)
    for Z in (.39,.76,1.1):rod('Falante',gran,(x,.416,zM+Z),(x,.445,zM+Z),.102)
sofa(10.41,8.41,zM,2.00,0,-1)
tab(7.85,9.35,zM,1.5,.45,.74,frame)
for i in range(52):
    x=7.178+i*.0261
    cb('Tecla',cer,x,9.275,3.702,.0241,.227,.03)
    if i%7 not in (2,6) and i<51:cb('Sustenido',frame,x+.012,9.338,3.733,.015,.121,.034)
tab(7.85,8.735,zM,.61,.38,.473,slate)
for z,r in [(3.19,.192),(3.399,.137)]:orb('Violão | tampo',oak,8.94,9.359,z,r,.068,r)
cb('Violão • braço',deck,8.94,9.37,3.742,.059,.056,.61);rod('Boca',frame,(8.94,9.26,3.34),(8.94,9.3,3.34),.052)
col('T 08   •   Cozinha e salão',T)
shelf(.03,4.47,5.38,5.947,0,2.52,True)
def sink(x,y,z,s=1):
    cb('Pia • borda inox',silver,x,y,z,.499,.86,.032,.013)
    cb('Pia • cuba',gran,x,y,z+.015,.427,.786,.014,.006)
    cb('Pia • fundo',inox,x,y,z+.022,.374,.712,.009,.004)
    cyl('Torneira de bancada',inox,x+s*.246,y,z,.398,.021)
    ln('Bica inox',inox,(x+s*.246,y,z+.39),(x,y,z+.39),.021)
    cyl('Arejador',inox,x,y,z+.341,.051,.018)
for x,X,y,Y in ((.021,.62,7.5,10.02),(.62,3.50,9.45,10.02),(-.795,-.17,.18,4.2)):
    box('Balcão • freijó',wood,x+.016,X-.016,y+.017,Y-.017,.063,.85,.013)
    box('Bancada de granito',gran,x,X,y,Y,.85,.91,.008)
    for j in range(4):
        if X-x>1:cb('Puxador',brass,x+(j+.5)*(X-x)/4,y+.004,.759,.218,.02,.019)
        else:cb('Puxador',brass,x+.002 if x<0 else X-.002,y+(j+.5)*(Y-y)/4,.759,.02,.218,.019)
sink(.321,8.71,.921,-1);sink(-.492,1.4,.917)
cb('Cooktop',off,1.95,9.726,.924,.806,.465,.024,.01)
for x in (1.76,2.14):
    for y in (9.62,9.83):cyl('Queimador',inox,x,y,.935,.016,.085)
cb('Refrigerador',inox,4.06,9.65,.956,.742,.695,1.91,.052)
cb('Puxador',frame,4.29,9.284,1.165,.024,.037,.94)
tab(2.10,7.45,0,1.20,.80)
for x in (1.8,2.40):
    for s in (-1,1):chair(x,7.45+s*.7,0,0,s)
tab(2.10,13.5,0,3.00,1)
for i in range(4):
    for s in (-1,1):chair(.975+i*.75,13.5+s*.796,0,0,s)
for s in (-1,1):chair(2.1+s*1.787,13.5,0,s,0)
for x in (2,5.85,9.7):
    for y in (11.60,15.6):
        cb('Tomada de piso • moldura',inox,x,y,.004,.302,.302,.008,.003)
        cb('Tampa basculante',gran,x,y,.009,.276,.276,.006)
        cb('Tampa • concreto',pol,x,y,.013,.257,.257,.004)
sofa(9.9,16.625,0,3,0,1);sofa(10.99,14.72,0,2.77,1,0)
sofa(8.166,14.07,0,.961,-1,0,ochre);tab(9.55,14.678,0,1.10,1.10,.364)
cb('Tapete | estar',linen,9.442,14.52,.007,3.752,3.188,.011)
for x in (1.15,2.10,3.05):
    cyl('Cabo do pendente',frame,x,13.5,2.154,h(13.5)-2.154,.009)
    cyl('Pendente',steel,x,13.50,2.03,.223,.218,.073)
    cyl('Luz • pendente',light,x,13.5,2.016,.018,.192)
col('T 09   •   Lavanderia, churrasqueira e mesa',T)
cb('Lava e seca',cer,-.523,2.45,.45,.603,.619,.80,.022)
for i,(m,r) in enumerate(((steel,.218),(inox,.198),(off,.17))):rod('Porta da lava e seca',m,(-.815-i*.014,2.45,.423),(-.838-i*.014,2.45,.423),r,k=36)
for y in (.16,3.414):
    ln('Varal • suporte',inox,(-3.4,y,2.133),(-1.48,y,2.133),.022)
    for x in (-3.4,-1.48):cyl('Varal • suspensão',steel,x,y,2.133,.544,.01)
for i in range(5):ln('Varal • haste',inox,(-3.35+i*.45,.16,2.13),(-3.35+i*.45,3.414,2.13),.009)
for k in range(3):
    a=Batch();x=-3.35+k*.45;y=.4+k*.58
    for i in range(29):
        q=y+i*.025
        a.v.extend([(x+.028*sin(i),q,2.13),(x+.085*sin(i*.9),q,1.46+.028*cos(i*.4))])
        if i:a.f.append((2*i-2,2*i,2*i+1,2*i-1));a.i.append(0)
    a.end('Roupa • varal', [white,linen,sage][k])
tab(-2.15,7.55,0,.90,1.90)
for y in (6.91,7.55,8.18):
    for s in (-1,1):chair(-2.15+s*.769,y,0,s,0)
cb('Churrasqueira • base',steel,-3.082,4.79,.461,.703,.931,.811,.046)
rod('Churrasqueira • tampa de ferro',gran,(-3.08,4.34,.959),(-3.08,5.24,.959),.338,k=36)
ln('Puxador • tampa',oak,(-2.73,4.539,1.09),(-2.73,5.041,1.09),.032)
cyl('Respiro',steel,-3.208,4.48,1.21,.304,.06)
col('S 04   •   Mobiliário técnico',B)
tab(1.46,.52,zB,1.924,.728);chair(1.45,1.224,zB)
for zz in range(7):cb('Estante do escritório',oak,.211,3.067,zB+.168+zz*.328,.41,2.903,.034)
for y in (1.63,2.625,3.57,4.505):cb('Montante • biblioteca',wood,.211,y,zB+1.121,.41,.039,2.21)
for j in range(5):
    for k in range(38):
        y=1.72+.069*k
        if abs(y-2.625)<.062 or abs(y-3.57)<.062 or random.random()>.85:continue
        hh=U(.171,.265)
        cb('Livro',pick([deck,slate,sage,linen,ochre,gran]),.237,y,zB+.188+j*.328+hh*.5,.273,.06,hh,.005)
sofa(2.786,4.345,zB,1.138,1,0,sage)
tab(7.7,7.55,zB,3.40,.8,.92,deck);shelf(8.64,11.07,5.42,5.92,zB)
shelf(7.223,10.888,.087,.56,zB);shelf(11.12,11.65,.62,5.03,zB)
shelf(.05,.618,11.11,16.82,zB,2.11,True)
shelf(5.91,6.88,2.64,3.28,zB,1.85,True)
for j in range(8):cb('Madeira • estoque',oak,11.39,7.71,zB+.053+j*.093,.351,3.51,.088,.004)
col('T 10   •   Cortinas e arandelas',T)
for X,l in ((.29,.54),(4.02,.36),(5.79,.385),(8.383,.264),(11.21,.53)):
    b=Batch()
    for j in range(59):
        y=17.033+.061*cos(j*pi*.36)
        x=X+l*(j/58-.5)
        b.v.extend([(x,y,.041+.008*sin(j)),(x,17.025+(y-17.033)*.7,2.92)])
        if j:b.f.append((2*j-2,2*j,2*j+1,2*j-1));b.i.append(0)
    b.end('Linho • pregas',linen,smooth=True)
for x in (.053,4.32,5.54,11.65):
    cb('Arandela • norte',steel,x,17.424,2.165,.102,.10,.28,.014)
    for z in (2.024,2.309):cb('Arandela • difusor',light,x,17.426,z,.079,.076,.008)
note('Interiores')
col('L 01   •   Lote, jardim e acesso',L)
def turf(x,X,y,Y):
    plane('Terreno • cota −0,15',grass,[(x,y,-.15),(X,y,-.15),(X,Y,-.15),(x,Y,-.15)])
for r0 in [(-22,38,-20,-10),(-22,-10,-10,-.15),(4.6,38,-10,-1.1),(12.8,38,-1.1,10.35),(-22,-.3,-.15,17.35),(12,38,10.35,17.35),(-22,5.405,17.35,19.4),(-22,-9.6,19.4,22.9),(-5.1,5.405,19.4,22.9),(-22,5.405,22.9,32.35),(11.895,38,17.35,32.35),(-22,38,32.35,60)]:turf(*r0)
for a0 in [(-250,250,-250,-20),(-250,250,60,250),(-250,-22,-20,60),(38,250,-20,60)]:
    plane('Continuidade da paisagem',grass,[(a0[0],a0[2],-.164),(a0[1],a0[2],-.164),(a0[1],a0[3],-.164),(a0[0],a0[3],-.164)])
def slope(off):return lambda x,y:-2.95+(y-17.35)*2.80/15+off
box('Rampa • 6,10 × 15,00',anti,5.60,11.70,17.35,32.35,slope(-.17),slope(0))
for x in (5.4,11.7):
    box('Rampa • contenção',con,x,x+.2,17.35,32.35,slope(-.12),.008,.012)
    box('Coroamento',anti,x-.01,x+.21,19.44,32.35,.008,.049,.01)
    for i in range(1,10):
        y=17.35+i*1.5
        box('Junta de concretagem',stone,x-.001,x+.201,y-.007,y+.007,slope(0),0)
rail(5.49,19.43,5.49,28.07,.05,1)
rail(11.815,19.38,11.815,28.07,.05,1)
a=Batch()
for i in range(56):
    y=17.68+i*.26;a.box(5.604,11.696,y,y+.017,slope(0),slope(.004))
for i in range(6):
    y=18.79+2.17*i;a.box(8.624,8.678,y,y+1.01,slope(.003),slope(.007),1)
a.end('Rampa • frisos e eixo',[con,white])
a=Batch()
for j in range(90):
    x=5.6+j*6.10/90;a.box(x,x+.043,17.36,17.571,-2.946,-2.927)
a.end('Grelha de captação',steel)
box('Acesso duplo',gravel,5.6,11.7,32.35,35.50,-.17,-.14)
box('Alameda',gravel,6.85,10.45,35.50,60,-.164,-.139)
box('Estacionamento externo',gravel,13,23,50,57,-.16,-.139)
box('Caminho de chegada',gravel,2.61,5.12,19.35,36.20,-.16,-.129)
for i in range(22):
    y=19.35+i*.763
    box('Placa • acesso',anti,2.75,4.99,y,y+.618,-.15,max(-.093,-.022-i*.023),.009)
box('Caminho • conexão',gravel,4.99,6.86,35.5,36.20,-.16,-.129)
box('Pátio • leste',gravel,-1.51,-.29,10.17,19.35,-.163,-.115)
for i in range(12):
    y=10.21+i*.756
    box('Placa • lateral',anti,-1.43,-.32,y,y+.64,-.147,-.073,.007)
col('L 02   •   Poço inglês e grelha',L)
box('Fundo • sul',con,4.6,12.8,-1.10,-.3,-2.79,-2.56)
box('Fundo • oeste',con,12,12.8,-.3,10.35,-2.79,-2.56)
box('Contenção • sul',con,4.6,12.91,-1.22,-1.10,-2.79,-.15)
box('Contenção • oeste',con,12.8,12.92,-1.10,10.35,-2.79,-.15)
box('Remate sul',con,4.6,4.69,-1.10,-.3,-2.79,-.15)
box('Remate oeste',con,12,12.8,10.28,10.35,-2.79,-.15)
b=Batch()
for i in range(165):
    x=4.6+i*.05;b.box(x,x+.013,-1.10,-.3,-.199,-.147)
for i in range(213):
    y=-.3+i*.05;b.box(12,12.8,y,y+.013,-.199,-.147)
for x in (12,12.398,12.77):b.box(x,x+.03,-.3,10.35,-.199,-.147)
for y in (-1.1,-.724,-.33):b.box(4.6,12.8,y,y+.025,-.199,-.147)
b.end('Grelha pisável • 80 cm',inox)
col('L 03   •   Lago, visor e deck',L)
edge=[(4.6,-.30),(4.6,-1.4),(4.21,-2.58),(3.6,-3.6),(2.39,-4.71),(1.4,-5.6),(-.62,-7.13),(-1.6,-7.6),(-3.7,-8.43),(-4.8,-8.6),(-6.55,-8.35),(-7.8,-7.8),(-8.65,-6.56),(-9,-5.4),(-8.71,-3.68),(-8.2,-2.60),(-7.1,-1.97),(-5.6,-1.40),(-3.85,-1.05),(-.30,-1.05),(-.30,-.30)]
bank=edge[1:]+[(4.6,-.30),(4.6,-.15),(-10,-.15),(-10,-10),(4.6,-10)]
plane('Margem do lago',grass,[(x,y,-.15) for x,y in bank])
b=Batch(); c=(-1.52,-3.51)
def deep(x,y,k):return (x+(c[0]-x)*k,y+(c[1]-y)*k)
for i in range(len(edge)):
    x,y=edge[i];X,Y=edge[(i+1)%len(edge)]
    l=math.hypot(X-x,Y-y)
    a,b1=(.03 if i<5 or i>=18 else .32),(.03 if (i+1)%len(edge)<5 or i+1>=18 else .32)
    if i==len(edge)-1:continue
    for t,t1,z,Z in [(0,.1,-.15,-.56),(.1,1,-.56,-.98),(1,1.55,-.98,-2.51)]:
        b.add([(x,y,z) if t==0 else (*deep(x,y,t*a),z),(*deep(X,Y,t*b1),z),(*deep(X,Y,t1*b1),Z),(*deep(x,y,t1*a),Z)],[(0,1,2,3)])
    if i<=17:
        for j in range(ceil(l/.39)):
            v=j/ceil(l/.39);q=U(.214,.437)
            orb('Seixo rolado',pick(rocks),x+(X-x)*v+U(-.10,.10),y+(Y-y)*v+U(-.11,.11),U(-.43,-.27),q,q*U(.71,1.36),q*U(.62,.92),.185,10)
b.end('Taludes e área de regeneração',rocks[0])
plane('Leito do lago',stone,[(x,y,-2.5) for x,y in edge[::-1]])
plane('Lago • cota −0,50',water,[(x,y,-.5) for x,y in edge[::-1]])
for i in range(11):box('Deck • tábua de cumaru',deck,-3.6,-.4,-2.35+i*.119,-2.24+i*.119,-.074,-.016,.006)
for x in (-3.42,-1.97,-.58):
    box('Barrote',wood,x-.047,x+.047,-2.35,-.94,-.174,-.074)
    for y in (-2.17,-1.15):cyl('Estaca • deck',deck,x,y,-2.5,2.36,.064)
for j in range(34):
    x=U(-2.43,3.72);y=U(-3.36,-1.36)
    orb('Seixo • leito',pick(rocks),x,y,-2.47,U(.086,.314),U(.122,.344),U(.1,.29),.1,10)
for i in range(15):
    x=U(-3,3.35);y=U(-3.55,-.6);z=U(-1.78,-.71)
    orb('Peixe',pick([ochre,slate,silver]),x,y,z,.185,.054,.076)
    plane('Nadadeira',ochre,[(x-.14,y,z),(x-.245,y,z+.07),(x-.232,y,z-.07)])
for i in range(44):
    th=U(pi*.86,1.54*pi);x=-3.44+U(3.6,4.64)*cos(th);y=-4.2+U(2.33,3.28)*sin(th)
    cyl('Ninfeia',pick(leaves),x,y,-.499,.006,U(.075,.197),k=18)
for k in range(6):
    x=-2.4;y=13
    if k==0:cyl('Cisterna • tampa',con,x,y,-.175,.109,1.20,k=56)
    else:cyl('Cisterna • inspeção',inox if k%2 else anti,x,y,-.069+.009*k,.011,.58-k*.043,k=40)
orb('Despensa fresca • talude',grass,-2.58,16.4,-.24,1.257,1.395,1.32,.038,32)
box('Geladeira enterrada • marco',con,-3.04,-2.09,17.15,17.98,-.175,.829,.035)
cb('Porta isolada',cer,-2.565,17.99,.332,.82,.062,.926,.022)
cb('Puxador',frame,-2.277,18.05,.308,.034,.031,.184,.008)
col('L 04   •   Horta e Sisteminha',L)
box('Canteiros • circulação',gravel,-10.87,-4.36,-.55,11.38,-.16,-.124)
for i in range(6):
    y=.16+i*1.86
    box('Canteiro • substrato',soil,-10.15,-4.85,y,y+1.136,-.128,.152)
    for x in (-10.17,-4.84):cb('Canteiro • topo',deck,x,y+.566,.03,.066,1.224,.326)
    for Y in (y,y+1.136):cb('Canteiro • prancha',deck,-7.5,Y,.032,5.34,.062,.331)
def patch(x,X,y,Y,z=0):
    for a,b in ((x,y),(x,Y),(X,y),(X,Y)):cyl('Estaca | sombrite',wood,a,b,-.15,1.21,.048)
    for a in (x,X):ln('Sombrite • cabo',(frame),(a,y,1.06),(a,Y,1.06))
    for b in (y,Y):ln('Sombrite • cabo',frame,(x,b,1.06),(X,b,1.06))
    b=Batch()
    for j in range(95):b.box(x,X,y+j*.0368,y+.017+j*.0368,1.036,1.042)
    for j in range(112):b.box(x+j*.04,x+.013+j*.04,y,Y,1.042,1.048)
    b.end('Sombrite • trama',leaves[7])
patch(-9.6,-5.1,19.4,22.9)
box('Sisteminha • leito',frame,-9.60,-5.1,19.4,22.9,-.86,-.844)
for x in (-9.60,-5.21):box('Talude • lona',frame,x,x+.11,19.4,22.9,-.85,-.124)
for y in (19.4,22.79):box('Talude • lona',frame,-9.49,-5.21,y,y+.11,-.85,-.124)
for j in range(26):
    orb('Tilápia',pick([slate,inox,gran]),U(-9.1,-5.61),U(19.74,22.555),U(-.71,-.23),.153,.047,.069,k=8)
box('Tanque • lâmina d’água',water,-9.49,-5.21,19.51,22.79,-.122,-.104)
ln('Travessa do biofiltro',steel,(-7.35,19.4,.86),(-7.35,22.9,.86),.027)
cyl('Balde de biofiltro',cer,-7.35,21.15,.194,.444,.154,.19)
for j in (-1,1):ln('Alça do biofiltro',frame,(-7.35+j*.176,21.15,.56),(-7.35,21.15,.86))
note('Terreno')
col('L 05   •   Paisagismo e pomar',L)
def sprout(A,p,th,l,w,z,bend,k,steps=5):
    x,y,h0=p
    cs=cos(th);ss=sin(th)
    vs=[];fs=[]
    for j in range(steps+1):
        v=j/steps;r=max(.01,sin(pi*v)**.76)*w
        a=x+v*cs*l;b=y+v*ss*l;c=h0+v*z+sin(pi*v)*bend
        vs.extend([(a-r*ss,b+r*cs,c+.24*r),(a,b,c),(a+r*ss,b-r*cs,c+.19*r)])
        if j:
            i=3*j
            fs.extend([(i-3,i-2,i+1,i),(i-2,i-1,i+2,i+1)])
    A.add(vs,fs,k)
def planted(batch,n,mats=leaves):return batch.end(n,mats,origin=(0,0,0))
def clone(o,p,s=1,name=None):
    a=obj(name or o.name.split('.')[0],o.data,p);a.scale=(s,s,s) if isinstance(s,(int,float)) else s;a.rotation_euler.z=U(0,2*pi);return a
def shrub(n,k=0):
    a=Batch()
    for j in range(32):
        l=U(.18,.56);sprout(a,(0,0,0),U(0,6.28),l,l*U(.045,.22),U(.14,.60),l*.44,pick([0,2,3,4,6,8]))
    return planted(a,n)
sh=shrub('Agapanto');sh.location=V((-3.79,10.5,-.15))
for i in range(95):
    t=U(pi*.74,1.66*pi)
    x=-3.51+cos(t)*U(4.22,4.89);y=-4.68+sin(t)*U(2.71,3.39)
    clone(sh,(x,y,-.51),U(.81,1.73),'Brejo • macrófita')
for j in range(6):
    for i in range(12):
        for v in range(2):clone(sh,(-9.902+i*.435,.452+j*1.86+.553*v,.144),U(.411,.71),'Folhosas')
for x,y in [(-4.11,10.35),(-4.12,5.51),(-4.4,4.4),(-3.72,17.16),(-1.87,15.26),(-4,13.72),(-4.09,12.82),(12.65,18.5),(13,19.15),(13.4,18.4),(-.35,19.36),(1.04,19.87)]:
    for i in range(6):clone(sh,(x+U(-.45,.45),y+U(-.42,.42),-.15),U(.45,1.41))
for x,y,z in ((.36,16.86,0),(-3.34,9.98,0),(-1.24,9.85,0),(3.43,13.52,.76),(7.35,8.28,2.95),(5.1,10.45,0),(4.13,16.92,0),(-.55,-1.84,-.015)):
    s=.4 if z==.76 else 1
    cyl('Cachepô',pick([ochre,cer,con]),x,y,z,.365*s,.144*s,.216*s)
    cyl('Terra',soil,x,y,z+.36*s,.012,.199*s)
    clone(sh,(x,y,z+.366*s),U(.7,1.57)*s)
def fruit(k):
    a=Batch()
    rodgeo(a,(0,0,0),(.09,.04,1.45),.162,.118,12,10)
    for j in range(10):
        th=j*2.4;L=U(1.1,2.01)*(1-.039*j)
        cen=Vector((L*cos(th),L*sin(th),2.8+j*.187+U(-.43,.34)))
        o=Vector((.09,.04,1.26));mid=cen*.52+o*.48+Vector((-.18,.096,.287))
        rodgeo(a,o,mid,.078,.048,9,10);rodgeo(a,mid,cen,.046,.018,7,10)
        for l in range(7):
            t=U(0,6.28);r=U(.16,1.055)
            end=cen+Vector((cos(t)*r,sin(t)*r,U(-.34,.79)))
            rodgeo(a,cen,end,.02,.006,6,10)
            for i in range(134):
                t=U(0,6.283);v=U(-1,1);r=.79*U(0,1)**.333
                st=end+Vector((r*cos(t)*sqrt(1-v*v),r*sin(t)*sqrt(1-v*v),v*r*.74))
                f=U(-1,1);q=U(0,6.28);L=U(.089,.184);dx=L*sqrt(1-f*f)*cos(q);dy=L*sqrt(1-f*f)*sin(q)
                p=Vector((dx,dy,L*f));d=Vector((sin(q)*L*.46,-cos(q)*L*.46,U(-.065,.065)))
                a.add([tuple(st-p),tuple(st+d*.83),tuple(st+p),tuple(st-d)],[(0,1,2,3)],pick([0,1,1,2,4,4,6,7,7,k]))
    return planted(a,'Pomar • frutífera',leaves+[bark])
trees=[fruit(i) for i in (2,3,5,8)]
for i,o in enumerate(trees):o.location=V((-16+i*5,-16,-.15))
raw=(wdir/'casa.html').read_text()
points=re.findall(r'<circle cx="(\d+)" cy="(\d+)" r="\d+" class="(tree2?)"',raw[raw.index('id="sitio"'):])
for x,y,t in points:
    x=int(x)/40-22;y=int(y)/40-20
    if y==-16 and x<=-1 and t=='tree':continue
    if y==30:y+=1.85
    s=U(.73,1.11) if t=='tree' else U(.72,.95)
    clone(pick(trees),(x,y,-.15),(s,s,s*U(.97,1.38)))
for x,y in [(15.5,3),(15.33,9),(16.8,15.58),(15.83,22.14),(16.09,29.61),(15,-4),(13.46,-10),(-12,3),(-11.9,14.3)]:
    clone(pick(trees),(x,y,-.15),U(.96,1.35))
for i in range(42):
    clone(pick(trees),(U(-26,48),U(-32,-23),-.17),U(1.32,2.17))
def banana():
    a=Batch()
    rodgeo(a,(0,0,0),(.17,.04,2.45),.17,.093,10,6)
    for i in range(16):
        t=i*2.4;z=i*.22-1.41;l=U(1.237,2.05)
        sprout(a,(.17,.04,2.17+.03*i),t,l,.31,z,.64,pick([1,2,3,4,6,7]),10)
    return planted(a,'Bananeira')
ban=banana();ban.location=V((30.4,-16.53,-.15))
for x,y in ((16.5,15),(-12.70,16),(-10.92,-3.21)):
    for k in range(6):clone(ban,(x+2*cos(k*pi/3),y+2*sin(k*pi/3),-.15),U(.72,1.25))
box('TEvap • leito',soil,30,32.4,-18,-10,-1.37,-.044)
for i in range(5):clone(ban,(31.62-.76*(i%2),-17.3+i*1.57,-.05),U(.82,1.15))
# Relva e maciços
ag=Batch()
for i in range(286):
    x=U(-.324,.324);y=U(-.32,.32);th=U(0,6.28);s=U(.015,.103)
    ag.add([(x-.004,y,0),(x+.004,y+.004,.0),(x+s*cos(th)*.52,y+s*sin(th)*.52,s)],[(0,1,2)],pick([1,2,3,6,8,9]))
tuft=planted(ag,'Gramado • touceira');tuft.location=V((0,20,-.15))
for i in range(448):
    x=U(-7,14);y=U(10.7,30)
    if (y>19.7 and (x<2.33 or x>12.2)) or (x<-1.8 and y<19.23):clone(tuft,(x,y,-.15),U(.79,1.32))
col('L 06   •   Piquetes e abrigos',L)
def fence(x,y,X,Y,ht):
    n=ceil(math.hypot(X-x,Y-y)/2.5)
    a=Batch()
    for i in range(n+1):
        u=x+(X-x)*i/n;v=y+(Y-y)*i/n
        a.box(u-.043,u+.043,v-.043,v+.043,-.15,ht)
    for j in range(1,7):rodgeo(a,(x,y,-.14+(ht+.11)*j/6),(X,Y,-.14+(ht+.11)*j/6),.009,segs=6,mat=1)
    a.end('Cerca • mourões e arame',[wood,steel])
def pen(x,X,y,Y,ht):
    for a in (x,X):fence(a,y,a,Y,ht)
    for b in (y,Y):fence(x,b,X,b,ht)
pen(21,36,-5,15,1.5);fence(28.5,-5,28.5,15,1.5)
pen(20,36,25,49,1.46)
fence(-22,-20,38,-20,1.12);fence(-22,-20,-22,60,1.12);fence(38,-20,38,60,1.12)
fence(-22,60,5.6,60,1.12);fence(11.7,60,38,60,1.12)
for x,y,d,n in ((26.5,-7,4,'Galinheiro'),(31.5,26,3.5,'Aprisco')):
    box(n+' • assoalho',deck,x,x+d,y,y+3,.17,.26)
    for p in (x,x+d):
        for q in (y,y+3):cb('Esteio',wood,p,q,1.17,.133,.133,2.64)
    for k in range(17):box(n+' • tábua',wood,x,x+d,y,y+.076,.26+.124*k,.375+.124*k)
    box(n+' • telha',dark,x-.32,x+d+.32,y-.28,y+3.28,lambda u,v:2.9-(v-y)*.16,lambda u,v:3.01-(v-y)*.16)
for x in (18,21.5):box('Composteira',wood,x,x+2.6,-10,-8,-.15,.9,.03)
col('L 07   •   Plantas junto ao visor',L)
for j in range(27):
    x=U(-1.8,3.3);y=U(-3.20,-.68)
    clone(sh,(x,y,-2.53),U(.56,1.37),'Planta aquática')
for j in range(11):
    x=-2.52+.61*j
    clone(sh,(x,-.59 if x>0 else -2.42,-2.525),U(.924,1.53),'Planta aquática')
col('M 07   •   Acessórios de banho',M)
for x,sg in ((.069,1),(3.125,-1)):
    for z in (3.977,4.932):
        ln('Fixação de ducha',inox,(x,.68,z),(x-sg*.059,.68,z),.027)
        if sg==1:ln('Cavalete | ducha junto ao vidro',inox,(x,.68,z),(x,.016,z),.02)
    cb('Porta-sabonete',inox,x+.064*sg,.805,3.848,.145,.314,.014,.004)
    for j,m in enumerate((sage,ochre)):
        cyl('Frasco',m,x+.056*sg,.758+j*.106,3.856,.156,.037)
        cyl('Tampa',gran,x+.056*sg,.758+j*.106,4.012,.028,.019)
for x in (1.045,2.155):
    cb('Borda polida • vidro',inox,x,1.35,4.027,.009,.017,2.142)
for x in (.538,2.68):
    cb('Box • trilho',inox,x,1.35,5.101,1.036,.018,.012)
for i in range(4):
    cb('Toalha',linen if i%2 else white,.553,3.208,3.865+.054*i,.302,.331,.058,.022)
col('C 05   •   Iluminação dos beirais',R)
for y in (1.9,5.14,8.66):
    for x in (-1.52,-3.01):
        cyl('Spot • gourmet',steel,x,y,gplane(-.092)(x,y),.096,.08)
        cyl('Spot • facho',light,x,y,gplane(-.10)(x,y),.008,.06)
for x in (1.15,3.77,6.81,10.43):
    cyl('Spot • varanda',frame,x,18.62,h(18.62)-.12,.12,.072)
    cyl('Spot • lente',light,x,18.62,h(18.62)-.128,.009,.064)
col('T 11   •   Detalhes de cozinha',T)
for i in range(4):
    x=-.684;y=3.37+i*.146
    cyl('Vaso • tempero',ochre,x,y,.91,.136,.063,.087)
    clone(sh,(x,y,1.033),.248,'Erva fresca')
for x,y,z in [(-2.157,7.573,.76),(9.53,14.68,.364),(2.141,7.43,.76)]:
    cyl('Bandeja',deck,x,y,z,.024,.207)
    cyl('Vaso de cerâmica',sage,x,y,z+.025,.216,.095,.064)
    cyl('Boca do vaso',gran,x,y,z+.241,.003,.051)
    clone(sh,(x,y,z+.24),.391,'Folhagem')
note('Sítio')
def world(studio=False):
    w=bpy.data.worlds.new("Ateliê | fundo marfim" if studio else "Céu | Bahia")
    w.use_nodes=True
    nd=w.node_tree.nodes;lk=w.node_tree.links.new;bg=nd.get('Background')
    bg.inputs[0].default_value=(.84,.87,.92,1);bg.inputs[1].default_value=1.02 if studio else .60
    if studio:
        p=nd.new('ShaderNodeLightPath');mul=nd.new('ShaderNodeMath');mul.operation='MULTIPLY_ADD';mul.inputs[1].default_value=1.67;mul.inputs[2].default_value=.84;lk(p.outputs[0],mul.inputs[0]);lk(mul.outputs[0],bg.inputs[1])
        bg.inputs[0].default_value=(1.0,.988,.93,1)
    else:
        tex=nd.new('ShaderNodeTexCoord');tex.location=(-1060,140);sep=nd.new('ShaderNodeSeparateXYZ');sep.location=(-800,140)
        ra=nd.new('ShaderNodeValToRGB');ra.location=(-456,160)
        lk(tex.outputs['Normal'],sep.inputs[0])
        mul=nd.new('ShaderNodeMath');mul.operation='MULTIPLY';mul.inputs[1].default_value=-1;mul.location=(-620,40);lk(sep.outputs[2],mul.inputs[0]);lk(mul.outputs[0],ra.inputs[0])
        r=ra.color_ramp;r.elements[0].color=(1.6,1.81,2.03,1);r.elements[1].color=(.36,.54,.87,1)
        r.elements.new(.26).color=(.57,.89,1.39,1)
        lk(ra.outputs[0],bg.inputs[0])
    return w
studio=world(True);daytime=world()
def lightAt(n,p,q,energy,size,parent,ty='AREA',color=(1,.8,.59)):
    d=bpy.data.lights.new(n,ty);d.energy=energy;d.color=color
    if ty=='SUN':d.angle=radians(size)
    else:d.shape='DISK';d.size=size
    a=obj(n,d,p,parent);a.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler()
    return a
lightAt('Sol • nordeste',(-9,14,10),(0,0,0),4.12,4.1,I,'SUN',(1,.82,.609))
for x,y,z,powr,size in [(4,14.7,3.63,276,3.2),(8.4,13.1,4.34,354,3.52),(1.91,1.83,6.48,156,2.21),(1.28,4.71,5.86,91,1.41),(2.1,8.21,5.51,158,1.72),(2.65,3.55,2.47,75,1.34),(6.86,12.93,4.51,85,2.62),(2.11,7.1,2.47,130,1.7),(5.85,5.59,2.415,95,1.8),(-2.33,6.28,2.42,143,1.7),(1.84,2,-.59,126,1.7),(8.46,7.18,-.68,181,1.8),(7.68,13.5,-.68,225,3.2),(8.61,8.92,5.15,187,2.1)]:
    lightAt('Preenchimento • interior',(x,y,z),(x,y,z-1),powr,size,I)
def camera(n,p,q,parent=I,lens=37,scale=None,shift=0):
    d=bpy.data.cameras.new(n);o=obj(n,d,p,parent);d.clip_end=600;d.clip_start=.04;d.lens=lens;d.shift_y=shift;d.passepartout_alpha=.92
    o.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler()
    if scale:d.type='ORTHO';d.ortho_scale=scale
    return o
def scene_setup(s,c,x,y,st=True):
    s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=True;s.cycles.max_bounces=6;s.cycles.transparent_max_bounces=16
    s.cycles.sample_clamp_indirect=4;s.cycles.diffuse_bounces=3
    s.render.resolution_x=x;s.render.resolution_y=y;s.render.resolution_percentage=100
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
    s.unit_settings.system='METRIC';s.unit_settings.length_unit='METERS'
    s.world=studio if st else daytime;s.camera=c
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=-.12 if st else -.12
    s.render.filepath='//'+s.name[:2]+'-Casa.png'
cams={}
cams['norte']=camera('01   •   Fachada nordeste',(-8.14,26.38,3.84),(3.85,12.286,3.48),lens=25.7,shift=.021)
cams['aerea']=camera('02   •   Cobertura e lago',(-17.8,36.9,18.32),(3.86,11.36,2.97),lens=36)
cams['lago']=camera('03   •   Margem do lago',(-3.68,-9.11,5.74),(1.09,.54,3.14),lens=16.2,shift=.023)
cams['sala']=camera('04   •   Salão e galeria',(10.842,16.14,1.55),(4.35,11.923,1.9),lens=18)
cams['gourmet']=camera('05   •   Gourmet',(-5.71,11.4,1.56),(-1.388,5.32,1.43),lens=24)
cams['banho']=camera('06   •   Banho master',(3.339,3.01,4.586),(1.565,.778,4.355),lens=16)
cams['leste']=camera('10   •   Leste e varanda',(-9.92,25.31,5.9),(3.78,11.6,3.53),lens=25.6)
cams['escritorio']=camera('07   •   Visor do lago',(3.86,4.84,-1.47),(1.98,.2,-1.53),lens=23)
cams['jardim']=camera('09   •   Entrada e varanda',(-3.4,28.82,1.54),(4.78,12.30,1.54),lens=26.5,shift=.095)
cams['sitio']=camera('08   •   Implantação',(8,20,110),(8,20,0),scale=89)
cams['sitio'].rotation_euler=(0,0,0)
scene_setup(sc,cams['aerea'],1920,1260,False)
def single(n,c,target,amount,xy,angle=(.0,.125,1)):
    s=bpy.data.scenes.new(n);s.collection.children.link(c);p=tuple(a+v*45 for a,v in zip(target,angle))
    a=camera(n,p,target,s.collection,scale=amount);scene_setup(s,a,*xy)
    lightAt('Luz de estudo',(-9,6,24),(0,0,0),2.06,18,s.collection,'SUN',(1,.88,.76))
    return s
lev={}
lev['sub']=single('02   •   Subsolo',B,(5.85,8.55,-1.45),17.1,(1440,1760),(0,.172,1))
lev['ter']=single('03   •   Térreo',T,(4.0,9.16,1.59),20.88,(1620,1800),(0,.169,1))
lev['mez']=single('04   •   Mezanino',M,(5.85,5.09,4.84),15.2,(1680,1450),(0,.19,1))
lev['cob']=single('05   •   Cobertura',R,(4.22,9.26,6.48),21.63,(1580,1800),(0,.13,1))
exp=bpy.data.scenes.new('06   •   Explodida')
for c,d in ((B,-7),(T,0),(M,7.2),(R,15)):
    e=obj(c.name,None,(0,0,d),exp.collection);e.instance_type='COLLECTION';e.instance_collection=c;e.empty_display_size=.24
ce=camera('Axonometria • desmontagem',(-30.05,51,33.1),(4.31,9.34,6.99),exp.collection,scale=30.67)
scene_setup(exp,ce,1300,2100)
lightAt('Luz de estudo',(-12,8,16),(0,0,0),2.81,12,exp.collection,'SUN',(1,.84,.68))
lev['exp']=exp
lev['implant']=bpy.data.scenes.new('07   •   Implantação')
for g0 in (B,T,M,R,L,I):lev['implant'].collection.children.link(g0)
scene_setup(lev['implant'],cams['sitio'],1500,1970,False)
def fit(s,layers,fac=1.115):
    cam=s.camera
    q=cam.rotation_euler.to_quaternion()
    v=[]
    for group,dz in layers:
        for o in group.all_objects:
            if o.type=='MESH':
                v.extend(q.inverted()@(o.matrix_world@Vector(t)+Vector((0,0,dz))-cam.location) for t in o.bound_box)
    A,B1=zip(*[(p.x,p.y) for p in v])
    cam.location+=q@Vector(((max(A)+min(A))/2,(max(B1)+min(B1))/2,0))
    r=s.render;mx=max(r.resolution_x,r.resolution_y)
    cam.data.ortho_scale=fac*max((max(A)-min(A))*mx/r.resolution_x,(max(B1)-min(B1))*mx/r.resolution_y)
    print(s.name,cam.data.ortho_scale,flush=True)
bpy.context.view_layer.update()
for k,c in zip(['ter','mez','sub','cob'],[T,M,B,R]):fit(lev[k],[(c,0)])
fit(exp,[(B,-7),(T,0),(M,7.2),(R,15)],1.091)
def presentation():
    bpy.context.window.scene=sc
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                sp=area.spaces.active
                sp.clip_end=700;sp.clip_start=.045
                sp.overlay.show_overlays=False
                sp.shading.type='SOLID';sp.shading.light='STUDIO';sp.shading.color_type='MATERIAL'
                sp.shading.show_cavity=True;sp.shading.cavity_type='BOTH'
                sp.shading.show_object_outline=False
                sp.shading.show_shadows=False
                sp.shading.show_specular_highlight=True
                reg=sp.region_3d
                reg.view_location=V((4.6,10,2.75));reg.view_rotation=cams['aerea'].rotation_euler.to_quaternion();reg.view_distance=30
                reg.view_perspective='CAMERA';reg.view_camera_zoom=9
    for o in bpy.context.view_layer.objects:o.select_set(False)
    for c in [B,T,M,R,L]:
        c.color_tag={B:'COLOR_04',T:'COLOR_02',M:'COLOR_03',R:'COLOR_05',L:'COLOR_04'}[c]
    sc['Estudo']='Casa de sítio • Bahia • versão 08'
    sc['Eixos']='Origem interna SE. Na cena +X = oeste, −Y = norte (frente), +Z = cima.'
    sc['Observação']='Estudo volumétrico e de acabamentos. Sem dimensionamento executivo.'
    bpy.context.view_layer.update()
presentation()
note('Cenas')
# Navegação nativa. Marcadores sem animação nem dependências de scripts.
order=['aerea','norte','jardim','leste','gourmet','sala','banho','lago','escritorio']
for j,key in enumerate(order,1):
    cameraO=cams[key]
    tag=cameraO.name.split('•')[-1].strip()
    cameraO.name='%02d  |  '%j+tag
    mk=sc.timeline_markers.new('%02d  '%j+tag,frame=j);mk.camera=cameraO
sc.frame_start=1;sc.frame_end=len(order);sc.frame_set(1);sc.camera=cams['aerea']
for k,s in lev.items():
    s.frame_start=1;s.frame_end=1
    s['Cotas']='Em metros. Origem no canto interno sudeste. Frente ao norte, na direção −Y.'
intro=bpy.data.texts.new('LEIA-ME   •   Casa de sítio')
intro.write('''CASA DE SÍTIO     /     BAHIA                                     ESTUDO 08

A cena 01 contém os objetos editáveis da casa e do terreno.
As cenas 02 a 05 compartilham as coleções do projeto. As edições
se refletem na casa e na axonometria explodida da cena 06.
A cena 07 mostra a implantação no lote de 60 × 80 m.

Na cena 01, use o teclado numérico 0 para entrar ou sair da câmera.
Com o cursor na vista 3D, as setas direita e esquerda alternam as
câmeras nos quadros 1 a 9. Renderize com F12 para ver os materiais.
A vista sólida usa apenas a cor de referência dos materiais.

01   Aérea                       06   Salão e galeria
02   Fachada nordeste            07   Banho master
03   Entrada e varanda           08   Lago e deck
04   Lateral leste               09   Visor do escritório
05   Área gourmet

Cotas em metros. Origem interna sudeste, X positivo para oeste,
Y negativo para o norte e Z para cima. Para reproduzir os pares
(x, y) do desenho com o norte para baixo, use (x, −y) no Blender.
Térreo 0,00 m. Terreno −0,15 m. Mezanino +2,95 m. Subsolo −2,95 m.

A planta principal usa os banheiros sociais A. A varanda segue a
cota de 5,60 m da planta. A porta fica deslocada para o lado da
varanda para evitar o vão da rampa. Rampa com 2,80 m de desnível
em 15 m horizontais. Perfis, mobiliário, esquadrias sem cota,
paisagismo e equipamentos têm dimensões indicativas.

As paredes são moduladas em fiadas com os dois furos detalhados
no topo dos cortes horizontais. O restante da alvenaria é um modelo
de acabamento, sem a geometria interna oculta. Lajes em concreto,
aço preto fosco, microcimento nas faces molhadas e meias-canas R50.
O modelo é um estudo arquitetônico. Instalações e estrutura são
esquemáticas e não foram dimensionadas para execução.
''')
def save():
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'Casa-Sitio-v8.blend'),compress=True)
    note('Salvo')
def render(s,k,pct=40,samples=4,prefix='prev',directory=wdir):
    if k in order:s.frame_set(order.index(k)+1)
    if k in cams:s.camera=cams[k]
    s.render.resolution_percentage=pct;s.cycles.samples=samples
    s.cycles.device='CPU';s.render.threads_mode='FIXED';s.render.threads=9
    s.render.filepath=str(directory/(prefix+k+'.png'))
    bpy.ops.render.render(write_still=True,scene=s.name)
    note(k)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    for k in args:
        if k=='save':save();continue
        render(lev.get(k,sc),k)
