"""Seccion 27: regla sellada del duelo"""
from medidas27 import CLV,NOM,BRU,np,math,pickle,INT,defaultdict,Counter
BAT={'2 largo alcance':[0,1],'3 orden ida y vuelta':[2],'4 repeticion cercana':[3,4,5,6],'5a palabras nuevas %':[7]}
def carga27(m):return dict(pickle.load(open(INT+f'cal27_{m}.pkl','rb')))
def matriz(Z,m,v,CLV=CLV):
    """texto x clave: media de las dos mitades"""
    S=sorted({a[3] for a in Z});return np.array([[np.mean([Z[m,v,h,s][k] for h in(0,1)]) for k in CLV] for s in S])
CLB=[CLV[0],BRU]+CLV[2:]      # la misma regla con las parejas en bruto
def lt(x,mu,sd,nu=5):
    """logaritmo de la densidad de Student: un solo desajuste enorme no decide el duelo"""
    return -np.log(sd)-(nu+1)/2*np.log(1+((x-mu)/sd)**2/nu)
def bandas27(X):return X.mean(0),np.maximum(X.std(0,ddof=1),1e-6)*math.sqrt(1+1/len(X))
def ventaja(x,B1,B2):return lt(x,*B1)-lt(x,*B2)
def fuera(M):
    """nueve % de falsas alarmas: que hace la regla con textos de los propios modelos, dejando cada uno fuera de sus bandas"""
    out={}
    for m in('S1','S2'):
        n=len(M[m,'A']);out[m]=[]
        for i in range(n):
            B={(q,v):bandas27(np.delete(M[q,v],i,0) if q==m else M[q,v]) for q in('S1','S2') for v in 'AB'};out[m].append(juzga27({v:M[m,v][i] for v in 'AB'},B))
    return out
TOPE=2.04
def juzga27(x,B):
    """x: {variedad: 8 claves}. Ventaja > 0 favorece a S1"""
    d={v:ventaja(x[v],B['S1',v],B['S2',v]) for v in 'AB'};z={(m,v):(x[v]-B[m,v][0])/B[m,v][1] for m in('S1','S2') for v in 'AB'};cae={}
    for m in('S1','S2'):
        F={v:np.abs(z[m,v])>TOPE for v in 'AB'};doble=[k for k in range(8) if F['A'][k] and F['B'][k] and z[m,'A'][k]*z[m,'B'][k]>0];cae[m]=(bool(doble) or max(F['A'].sum(),F['B'].sum())>=3,doble,{v:np.flatnonzero(F[v]).tolist() for v in 'AB'})
    return dict(total=float(d['A'].sum()+d['B'].sum()),d=d,z=z,cae=cae)
def veredicto(o,sim):
    a=np.array([s['total'] for s in sim['S1']]);b=np.array([s['total'] for s in sim['S2']]);p2=(1+np.sum(b>=o))/(1+len(b));p1=(1+np.sum(a<=o))/(1+len(a))
    return ('GANA S1' if o>0 and p2<=.05 else 'GANA S2' if o<0 and p1<=.05 else 'EMPATE'),p1,p2
def tabla27(CLV=CLV,refs=True):
    from calibra27 import MODN27
    Z={m:carga27(m) for m in('S1','S2')};M={(m,v):matriz(Z[m],m,v,CLV) for m in Z for v in 'AB'};B={k:bandas27(X) for k,X in M.items()};d=[M_['_descifra'] for M_ in Z['S2'].values()];print('S2: textos que se descifran sin un solo error',f'{sum(x[0] for x in d)} de {len(d)} ({sum(x[0] for x in d if not x[3])} de {sum(not x[3] for x in d)} si no se pierde ninguna letra); nulas {100*np.mean([x[1] for x in d]):.1f} %; letras de mensaje por texto {np.mean([x[2] for x in d]):.0f}; letras perdidas {np.mean([x[3] for x in d]):.1f}; grupos {np.mean([x[4] for x in d]):.0f}; palabras en la clave {np.mean([x[5] for x in d]):.0f}')
    for v in 'AB':
        print(f'== {v}: media (desviacion entre textos), media de las dos mitades');print(' '*36+' | '.join(f'{k[:22]:22}' for k in CLV))
        for m in('S1','S2') if not refs else('S1','S2','S1m0','S1p0','S2d','nbpc','timm','celso','cocina'):
            try:X=M.get((m,v));X=matriz(carga27(m),m,v,CLV) if X is None else X
            except FileNotFoundError:continue
            print(f'{MODN27[m]:36}'+' | '.join(f'{a:8.2f} ({b:.2f})       ' for a,b in zip(X.mean(0),X.std(0,ddof=1))))
        print('separacion S1-S2 en desviaciones     '+' | '.join(f'{(a-b)/math.sqrt((c*c+e*e)/2):8.2f}              ' for a,b,c,e in zip(B['S1',v][0],B['S2',v][0],B['S1',v][1],B['S2',v][1])))
    s=fuera(M);print('\nQue dice la regla con textos de los propios modelos (cada uno fuera de sus bandas):')
    for m in s:print(f'  textos de {m}:',dict(Counter(veredicto(x["total"],s)[0] for x in s[m])),'| ventaja media',round(np.mean([x['total'] for x in s[m]]),2),'| dan S1 por caido',sum(x['cae']['S1'][0] for x in s[m]),'| dan S2 por caido',sum(x['cae']['S2'][0] for x in s[m]),'de',len(s[m]))
    return M,B,s
if __name__=='__main__':
    tabla27();print('\n######## la misma regla con las parejas repetidas en bruto');tabla27(CLB,False)
