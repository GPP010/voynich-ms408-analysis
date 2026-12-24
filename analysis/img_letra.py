"""EXPLORATORIO: misma base aditiva (letra izquierda + letra derecha, solo casos intra) para debiles, firmes y otros espacios ante a,k,l. IC por renglones dentro de folio."""
from img_parejas import *
def base(I,w=2.):
    l=sorted({q['a'] for q in I});r=sorted({q['b'] for q in I});li={c:1+i for i,c in enumerate(l)};ri={c:1+len(l)+i for i,c in enumerate(r)};K=1+len(l)+len(r)
    y=np.array([q['g'] for q in I]);mu=y.mean();A=np.zeros((len(I),K));A[:,0]=1;A[np.arange(len(I)),[li[q['a']] for q in I]]=1;A[np.arange(len(I)),[ri[q['b']] for q in I]]=1
    M=A.T@A;M[np.arange(1,K),np.arange(1,K)]+=w*w;c=np.linalg.solve(M,A.T@(y-mu));return lambda q:mu+c[0]+(c[li[q['a']]] if q['a'] in li else 0)+(c[ri[q['b']]] if q['b'] in ri else 0)
def cat(q):
    if id(q) in MAL:return None
    if q['e']==0:return 'I' if q['g']<1.5 else None
    if q['k'] in PA:return 'deb'
    if q['c']=='firme':return 'fir'
    if q['b'] in 'akl':return 'otr'
def calc(Q,sel=lambda q:True):
    f=base([q for q in Q if cat(q)=='I']);o={}
    for c in('deb','otr','fir'):
        z=[q for q in Q if cat(q)==c and sel(q)];o[c]=np.mean([q['g']-f(q) for q in z]);o['b_'+c]=np.mean([f(q) for q in z]);o['n_'+c]=len(z)
    o['deb/fir']=o['deb']/o['fir'];o['otr/fir']=o['otr']/o['fir'];o['deb-otr']=o['deb']-o['otr'];return o
if __name__=='__main__':
    by={};[by.setdefault(q['p'],{}).setdefault(q['n'],[]).append(q) for q in ok]
    for t,sel in(('todos',lambda q:True),('solo seguros',lambda q:q['e']==1)):
        o=calc(ok,sel);B=[calc([q for p in sorted(by) for i in rg.integers(0,len(by[p]),len(by[p])) for q in list(by[p].values())[i]],sel) for _ in range(500)]
        print(t,{c:o['n_'+c] for c in('deb','otr','fir')});[print('  %s %.2f [%.2f,%.2f]'%(k,o[k],*np.percentile([b[k] for b in B],[2.5,97.5]))) for k in('b_deb','b_otr','b_fir','deb','otr','fir','deb/fir','otr/fir','deb-otr')]
    for k in('ra','sa','lk'):
        y=[q['g'] for q in ok if q['k']==k and q['e']==0 and id(q) not in MAL];z=[q['g'] for q in ok if q['k']==k and q['e']==0 and id(q) not in MAL and id(q) not in VIS];print('base',k,'n',len(y),'%.2f'%np.mean(y),'| sin huecos visibles n',len(z),'%.2f'%np.mean(z))
