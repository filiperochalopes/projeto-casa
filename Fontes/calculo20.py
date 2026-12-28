"""Pré-dimensionamento da R20. Todas as potências, percursos e coincidências editáveis são hipóteses."""
from pathlib import Path
import math,csv,json
D=Path(__file__).resolve().parent
P=json.loads((D/'R20.json').read_text())
E=P['eletrica']
C=E['circuitos'];A=E['clima'];B=E['banco']
# VA previstos, comprimento de ida em m, fração de uso em três situações, par 220/127 ou fase 380/220.
# C34 é a entrada do inversor de reserva. O trânsito para QDE é contado apenas nas saídas finais.
rows=[
(1400,26,.25,.4,.5,'BC'), (1200,18,.2,.2,.15,'AB'),(2200,18,0,.4,0,'CA'),(1200,24,.1,.1,.05,'BC'),
(2600,32,.45,.65,.25,'BC'),(800,23,.25,.2,.25,'BC'),(1200,30,.25,.35,.2,'CA'),(1800,21,.15,.1,.05,'AB'),
(2000,16,.1,.85,.2,'CA'),(6500,19,0,0,0,'CA'),(1800,25,.05,.5,0,'BC'),(1900,24,.05,.5,0,'BC'),
(1800,22,0,1,0,'CA'),(1100,26,.35,.55,.15,'AB'),(900,31,.25,.3,.15,'BC'),(1800,23,.1,.1,0,'CA'),
(2200,24,0,0,0,'CA'),(1000,23,0,0,0,'AB'),(1200,24,.25,1,0,'BC'),(1000,21,0,.25,0,'BC'),
(1500,82,0,0,1,'BC'),(600,77,1,.5,1,'AB'),(800,62,0,.2,.2,'CA'),(600,36,0,0,0,'AB'),
(200,55,1,1,1,'BC'),(300,60,0,1,0,'AB'),(3500,25,0,0,0,'AB'),(600,15,.5,1,.5,'BC'),
(3000,20,0,0,0,'AB'),(1500,27,.1,.75,0,'CA'),(5764,22,.65,1,0,'AB'),
(160,25,.5,1,.5,'BC'),(180,12,.4,.4,.4,'BC'),(5000,21,0,0,0,'BC'),(0,32,0,0,0,'CA'),(400,65,0,0,0,'AB')]
# B1, cobre PVC, 2 carregados, 30 °C. Fator agregado de estudo 0,80. Não vale para trechos enterrados.
iz={1.5:17.5,2.5:24,4:32,6:41,10:57,16:76,25:101,35:125}
def trecho(va,L,light=False,frac=2.5):
 if not va:return dict(amp=None,teste=None,mm=None,dv=None)
 amp=va/220;dj=next(i for i in [10,16,20,25,32,40,50] if i>=amp)
 for mm,cap in iz.items():
    dv=2*.0225*L*amp/mm/220*100
    if mm>=(1.5 if light else 2.5) and cap*.80>=dj and dv<=frac:
        return dict(amp=round(amp,2),teste=dj,mm=mm,dv=round(dv,2))
 raise ValueError(va)
for c,(va,L,noite,pico,chuva,f) in zip(C,rows,strict=True):
 c.update(va=va,m=L,usoSim=[noite,pico,chuva],par=f,fase=f[0])
 c.update(trecho(va,L,c['tipo']=='L',1.05 if c['id']=='C34' else (1.4 if c['quadro']=='QDE' else 2.5)))
 if c['reserva']:c.update(amp=None,teste=None,mm=None,dv=None)
def soma(case):
 return sum(c['va']*case(c) for c in C if not c['reserva'] and c['id']!='C34')
def scenario(title,func,charge=0):
 s={k:soma(lambda c:func(c)*(c['par']==k))+(charge if k=='BC' else 0) for k in ['AB','BC','CA']}
 w=sum(s.values());a,b,c=[v/220 for v in s.values()]
 return dict(nome=title,va=round(w),grupos=list(map(round,s.values())),i220=[round(math.sqrt(j*j+k*k+j*k),1) for j,k in [(a,c),(b,a),(c,b)]],i380=[round(v,1) for v in [a,b,c]],monofasica=round(w/220,1),recarga=charge)
cases=[scenario('Noite nos quartos',lambda c:c['usoSim'][0]),scenario('Casa ocupada',lambda c:c['usoSim'][1]),scenario('Chuva com rede',lambda c:c['usoSim'][2]),scenario('Manutenção na torre',lambda c:1 if c['id'] in ('C17','C18') else c['usoSim'][0]),scenario('Soma das cargas',lambda c:1)]
E['cenarios']=cases
# Retorno do inversor ao QDE, com as cargas do QDE e sem a recarga.
E['retorno']=trecho(2640,21,False,.65)
E['retorno'].update(m=21,va=2640)
E['futuro']=sum(c['va'] for c in C if c['reserva'])
E['qdeVA']=sum(c['va'] for c in C if c['quadro']=='QDE')
B['util']=round(B['kWh']*B['modulos']*B['janela']*B['rendimento'],4)
for r in A['salas']:
 u,U,w,h=r['dim'];area=round(u*U-w*h,3);ad=600*(r['pessoas']-1+r['eletronicos'])
 r.update(area=area,btuh=round(area*r['solar']+ad),forte=round(area*800+ad),m=round(sum(math.dist(j,k) for j,k in zip(r['rota'],r['rota'][1:])),2))
assert len(C)==36 and sum(r['ev'] for r in A['salas'])<=A['limite']
assert all(c['par']==C[33]['par'] for c in C if c['quadro']=='QDE')
if __name__=='__main__':
 (D/'Cargas20.json').write_text(json.dumps(E,ensure_ascii=False,indent=2)+'\n')
 print('QDE',E['qdeVA'],'reservas',E['futuro'],'salas',sum(s['btuh'] for s in A['salas']),B['util'])
 for item in cases:print(item)

