"""Potencia: habitos simulados sobre los casos reales (cuantos hay y su composicion, nunca los sucesos). Salida: se anade a r60.txt"""
from escala17 import *
DD=Dat(NP=24);NP=len(DD.part);Z=[DD.eje(t) for t in range(NP)];L=np.array([z[0] for z in Z]);N=np.array([z[1] for z in Z]).mean(0)[None].repeat(NP,0);F=np.array([ejes2(DD,t) for t in range(NP)]);b=DD.b
l=L.mean(0);LT=l.copy();Vb={}
for x in np.unique(b):
    k=np.flatnonzero(b==x);nv=N[0,k].mean()/2;v=max(.05**2,l[k].var(ddof=1)-nv) if len(k)>1 else .1**2;LT[k]=l[k].mean()+(l[k]-l[k].mean())*v/(v+nv);Vb[x]=math.sqrt(v*nv/(v+nv))
# por hoja, como en la seccion 16: diferencia normal entre hojas 0,46 en d- y 0,58 en -m
def sim(a):
    esc,h,s=a;r=np.random.default_rng([s,HB.index(h),len(esc)]);be={'d_inicial':-2.2,'m_cierre':.8}[h];tt={'d_inicial':.46,'m_cierre':.58}[h];lt=LT+np.array([r.normal(0,Vb[x]) for x in b]);tr=math.sqrt(max(.01,tt**2-(be*.12)**2))
    if esc=='escala unica':d=be*lt+r.normal(0,tr,DD.nu)
    elif esc=='escala media':d=be*(.5*lt+.5*np.array([l[b==x].mean() for x in b]))+r.normal(0,tr,DD.nu)
    elif esc=='estados':d=be*np.array([l[b==x].mean() for x in b])+r.normal(0,tt,DD.nu)
    else:d=be*lt+r.normal(0,tr,DD.nu)+.8*np.sign(be)*(F.mean(0)-F.mean())
    j,lo,_=DD.C[h];y=(r.random(len(j))<1/(1+np.exp(-(lo+d[DD.lu[j]]-(d.mean()))))).astype(float);D_,V=DD.delta(h,y);sg=np.sign(be);o={}
    for m in('bloques','A','B','A-G'):q=prueba17(L,N,D_,V,b,m,T2[h],sg,150,120,s);o[m]=(q['R'],q['p'],*q['ic'])
    o['seg']=segunda(L,D_,V,b,T2[h],F,150,s);return esc,h,o
if __name__=='__main__':
    E=('escala unica','escala media','estados','dos perillas')
    with Pool(9) as p:Q=p.map(sim,[(e,h,s) for e in E for h in('d_inicial','m_cierre') for s in range(90)],chunksize=2)
    G=defaultdict(list);[G[e,h].append(o) for e,h,o in Q]
    for h in('d_inicial','m_cierre'):
        for e in E:
            g=G[e,h];print(f'{h:10} {e:14}',' | '.join(f"{m}: R med {np.nanmedian([o[m][0] for o in g]):+.2f} (10-90 {np.nanpercentile([o[m][0] for o in g],10):+.1f} a {np.nanpercentile([o[m][0] for o in g],90):+.1f}), p<0,05 {100*np.mean([o[m][1]<.05 for o in g]):.0f}%, techo<0,5 {100*np.mean([o[m][3]<.5 for o in g]):.0f}%" for m in('bloques','A','B','A-G')),f"| 2o eje p<0,025 {100*np.mean([o['seg'][1]<.025 for o in g]):.0f}%",flush=True)
