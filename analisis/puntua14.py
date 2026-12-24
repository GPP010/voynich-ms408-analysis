"""Tabla final del duelo. Salida r46.txt"""
from corre14b import *
R=pickle.load(open(INT+'ref14.pkl','rb'));T=R['V']['espacio',None];N_={'N0':'Naibbe publicada','N':'Naibbe encadenada','Np':'Naibbe puntero','Ns':'Naibbe enc.+baraja/secc.','R':'rejilla unica','Rs0':'rejilla/secc.','Rs':'rejilla/secc.+union','V0':'barajado variedad','Vs':'barajado seccion','Vs+':'barajado secc.+union'}
Z={}
for q in('sin','capa'):
    for a,M in pickle.load(open(INT+f'fin14_{q}.pkl','rb')):Z.setdefault((a[0],a[1],a[3]),[]).append(M)
L=lambda h:''.join(ver(h[k])[0].upper() for k in range(1,8));tot=lambda h:sum(h.values());O={}
def med(Ms): return media([{k:v for k,v in m.items() if k in('A','B','AB')} for m in Ms])
if __name__=='__main__':
    print('total = suma de las 7 huellas (max 7). s3, s7 = semillas de 8 en que cumple. Dentro de [] sin capa; despues, con capa');print(f"{'':30}"+'    '.join(map(str,range(1,8)))+'   total s3 s7 |  con capa')
    h=puntos(T,T,R)[1];h=puntos(R['V']['union',None],T,R)[1];print(f"{'Voynich dudosos unidos':28}",' '.join(f'{h[k]:.2f}' for k in h),L(h))
    for m,l in ORDEN:
        t=[]
        for c in(False,True):
            Ms=Z[m,l,c];M=med(Ms);h=puntos(M,T,R)[1];S=[puntos(x,T,R)[1] for x in Ms];O[m,l,c]=(M,h,S);t.append(' '.join(f'{h[k]:.2f}' for k in h)+f"  {tot(h):.2f}  {sum(x[3]>=.75 for x in S)}  {sum(x[7]>=.75 for x in S)} {L(h)}")
        print(f"{N_[m]+' '+l:28}",t[0],'|',t[1])
    print('\ntotales por semilla, sin capa:',{N_[m]+' '+l:(round(min(map(tot,O[m,l,False][2])),2),round(max(map(tot,O[m,l,False][2])),2)) for m,l in ORDEN})
    print('\n% de 200 remuestreos del Voynich en que supera a: barajado variedad / barajado seccion (sin capa); diferencia media')
    for m,l in ORDEN:
        d=[[tot(puntos(O[m,l,False][0],b,R)[1])-tot(puntos(O[v,'-',False][0],b,R)[1]) for b in R['B']] for v in('V0','Vs')];print(f"{N_[m]+' '+l:28}",' / '.join(f'{100*np.mean(np.array(x)>1e-9):.0f}% ({np.mean(x):+.2f})' for x in d))
    print('\ntolerancia minima 0,10 / 0,15 / 0,20 y objetivo con dudosos unidos')
    s=open('duelo14.py').read();src=s[s.index('def puntos'):s.index('def desajuste')];F={}
    for f in('.1','.2'):g={**globals()};exec(src.replace('.15*abs(d)',f+'*abs(d)'),g);F[f]=g['puntos']
    for m,l in ORDEN:
        M=O[m,l,False][0];x=[F['.1'](M,T,R)[1],O[m,l,False][1],F['.2'](M,T,R)[1],puntos(M,R['V']['union',None],R)[1]];print(f"{N_[m]+' '+l:28}",' | '.join(f'{L(h)} {tot(h):.2f}' for h in x))
    K=[k for h in SUB for k in SUB[h]]
    for v in 'AB':
        X_=K+(['_secm2'] if v=='B' else [])+['_tipos','_long','_rep'];print('\n==',v,f"{'':24}"+' '.join(f'{k:>6}' for k in X_));print(f"{'VOYNICH':29}"+' '.join(f'{T[v][k]:6.2f}' for k in X_));print(f"{'cero':29}"+' '.join(f"{R['cero'][v].get(k,float('nan')):6.2f}" for k in X_));print(f"{'latin claro':29}"+' '.join(f"{np.nanmean([c[v].get(k,np.nan) for c in R['claro'][:4]]):6.2f}" for k in X_ if k!='_secm2'))
        for m,l in ORDEN:print(f"{N_[m]+' '+l:29}"+' '.join(f'{O[m,l,False][0][v][k]:6.2f}' for k in X_))
    print('\nAB comun, div',{N_[m]+' '+l:(round(O[m,l,False][0]['AB']['comun'],2),round(O[m,l,False][0]['AB']['div'],2)) for m,l in ORDEN})
    print('d- interior/inicio, semilla 0:',{N_[m]+' '+l:(Z[m,l,False][0]['A']['_d'],Z[m,l,False][0]['B']['_d']) for m,l in ORDEN},'Voynich',(T['A']['_d'],T['B']['_d']))
    print('\nExceso de palabras enteras en los textos de cada modelo (Ip, E, % exclusivas), media de 3 semillas; Voynich: A 0,104 +0,0018 6,7 | B 0,134 +0,0101 6,3')
    for m,l in ORDEN:print(f"{N_[m]+' '+l:28}",' | '.join('%.3f %+.4f %.1f'%tuple(np.mean([x['_E',q] for x in Z[m,l,False] if ('_E',q) in x],0)) for q in CON))
