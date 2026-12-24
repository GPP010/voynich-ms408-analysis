"""Exploratorio: ¿regla de clase tambien al comienzo? ch-, sh- y a- desaparecen; d-, y-, s-, t- delante de ellas suben"""
from marca19 import *
Z=zonas();rg=np.random.default_rng(4)
def cl0(w):return 'ch,sh,a' if w[0] in 'CSa' else 'd,y,s,t+ch,sh,a' if re.match('[dyst][CSa]',w) else 'otra'
def f(L):
    L=[l for l in L if not l['ini']];F=[cl0(l['ws'][0]) for l in L if ok(l['ws'][0])];I=[cl0(w) for l in L for w in l['ws'][1:] if ok(w)];g=lambda S,k:100*np.mean([x==k for x in S]);return [g(S,k) for k in('ch,sh,a','d,y,s,t+ch,sh,a') for S in(F,I)]
print('comienzo de renglon / interior, %: palabras en ch-, sh-, a- | las mismas con d-, y-, s-, t- delante | suma')
for z in ZON:
    a=f(Z[z]);B=np.array([f(remues(Z[z],rg)) for _ in range(200)]);s=B[:,0]+B[:,2]-B[:,1]-B[:,3];print(f'  {z:5s} {a[0]:.0f}/{a[1]:.0f} | {a[2]:.0f}/{a[3]:.0f} | {a[0]+a[2]:.0f}/{a[1]+a[3]:.0f}  diferencia de la suma {a[0]+a[2]-a[1]-a[3]:+.0f} ({np.percentile(s,5):+.0f} a {np.percentile(s,95):+.0f})')
print('que se pone delante, por zona:',{z:Counter(l['ws'][0][0] for l in Z[z] if not l['ini'] and ok(l['ws'][0]) and re.match('[dyst][CSa]',l['ws'][0])).most_common(4) for z in ZON})
# suma de clases al cierre, con intervalo
def g(L):
    C=casos(L);k=lambda w:'m' if w[-1]=='m' else 'c' if re.search('[ao](l|r|i*n)$',w) else 'x';F,I=[[k(c[1]) for c in C if c[2]==q] for q in(True,False)];h=lambda S,x:100*np.mean([y==x for y in S]);return [h(F,'c'),h(I,'c'),h(F,'m'),h(I,'m')]
import pickle;o={}
print('cierre / interior: a/o + l, r, in | -m | suma')
for z in ZON:
    a=g(Z[z]);B=np.array([g(remues(Z[z],rg)) for _ in range(200)]);s=B[:,0]+B[:,2]-B[:,1]-B[:,3];o[z]=a;print(f'  {z:5s} {a[0]:.0f}/{a[1]:.0f} | {a[2]:.0f}/{a[3]:.0f} | {a[0]+a[2]:.0f}/{a[1]+a[3]:.0f} ({a[0]+a[2]-a[1]-a[3]:+.0f}; {np.percentile(s,5):+.0f} a {np.percentile(s,95):+.0f})')
pickle.dump(o,open('intermedios/clase19.pkl','wb'))
print('-ly/-ldy antes de un dibujo y en el resto del interior, por zona:',' '.join(f"{z} {100*np.mean([bool(LY.search(c[1])) for c in casos(Z[z]) if c[5]=='|'] or [0]):.0f}/{100*np.mean([bool(LY.search(c[1])) for c in casos(Z[z]) if c[5] in '.,']):.1f} (n={sum(c[5]=='|' for c in casos(Z[z]))})" for z in ZON))
