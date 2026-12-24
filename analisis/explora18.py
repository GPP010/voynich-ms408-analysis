"""Exploratorio (despues de abrir los datos): donde esta el exceso de f58, que familia comparte, secuencia e+d, recto/vuelto"""
from corre18 import *
G=nombre();P={k:pals(junta(v)) for k,v in G.items()};R=Ref(P['M3B'])
print('== raices de f58: observado, esperado si nada cambia, esperado si solo se borra -edy');n=len(P['f58']);o=Counter(r if r in R.S else '*' for _,r,*_ in P['f58']);e=np.exp(R.lf)*n;d=e*(1-R.qv);d=d/d.sum()*n
for i in np.argsort(-e)[:26]:print(f'  {R.K[i] or "(nada)":7s} q_edy {R.qv[i]:.2f}  obs {o[R.K[i]]:4d}  igual {e[i]:6.1f}  borrado {d[i]:6.1f}')
print('== familias de terminacion, % de todas las palabras');B=['f58','Q2','Rec','Bot2','Baln','O-S','A-G']
T={b:np.bincount([x[2] for x in P[b]],minlength=NG)/len(P[b])*100 for b in B}
for g in range(NG):print(f'  {GR[g]:5s}',' '.join(f'{b}:{T[b][g]:5.1f}' for b in B))
print('== exceso de cada terminacion en f58 segun la raiz acepte -edy o no (obs/esp a igual raiz y posicion, esperado con -edy quitada)')
for nm,f in(('raices sin -edy (q<0,04)',lambda r:R.p(r)[0]<.04),('raices con -edy (q>=0,10)',lambda r:R.p(r)[0]>=.10)):
    X=[x for x in P['f58'] if x[2] and f(x[1])];E=sum((lambda v:np.r_[0,v[1:]/(1-v[0])])(R.p(r,p)) for _,r,_,p,_ in X);O=np.bincount([x[2] for x in X],minlength=NG);print(' ',nm,len(X),' '.join(f'{GR[g]}:{O[g]}/{E[g]:.0f}' for g in range(1,NG) if E[g]>3 or O[g]>3))
print('== hueco ocupado por clases: vocal+liquida (ol,eol,or,al,ar) y su vocal')
for a,b in PAR:
    v=theta(*(lambda A,RR:([x for x in A if x[2]] if (a!='Bot2') else A,RR,1. if a!='Bot2' else .41))(P[a],Ref(P[b])))[0];print(f'  {a}/{b}: liquidas {sum(v[IG[g]] for g in("ol","eol","or","al","ar")):.2f}; con o {sum(v[IG[g]] for g in("ol","eol","or")):.2f}; con a {v[IG["al"]]+v[IG["ar"]]:.2f}; nasales {v[IG["ain"]]+v[IG["m"]]:.2f}; en -y {sum(v[IG[g]] for g in("ey","eey","y","dy","ody")):.2f}')
print('== e+d: % de palabras con ed no final en -edy; con -edy; con od; con e; con banco C/S')
for b in B:
    W=[x[4] for x in P[b]];N=len(W);f=lambda c:100*sum(map(c,W))/N;print(f'  {b:5s} ed fuera de -edy {f(lambda w:"ed" in re.sub("e+dy$","",w)):.2f}  -edy {f(lambda w:w.endswith("edy")):.1f}  od {f(lambda w:"od" in w):.1f}  -dy sin e {f(lambda w:bool(re.search("[^e]dy$",w))):.1f}  con e {f(lambda w:"e" in w):.1f}  ee {f(lambda w:"ee" in w):.1f}  e sin contar -edy {f(lambda w:"e" in w and not w.endswith("edy"))/ (1-f(lambda w:w.endswith("edy"))/100):.1f}  C/S {f(lambda w:bool(re.search("[CS]",w))):.1f}  fin en vocal+l/r {f(lambda w:bool(re.search("[ao][lr]$",w))):.1f}')
print('== f58: las que si llevan ed',Counter(x[4] for x in P['f58'] if 'ed' in x[4]))
print('== recto / vuelto de f58');L=G['f58'][0]['L'];Pr,Pv=[pals([l for l in L if l['page']==q]) for q in('f58r','f58v')]
a,b=[np.bincount([x[2] for x in q],minlength=NG)/len(q)*100 for q in(Pr,Pv)];print('  term.',' '.join(f'{GR[g]}:{a[g]:.1f}/{b[g]:.1f}' for g in range(NG)))
c,d=Counter(x[1] for x in Pr),Counter(x[1] for x in Pv);print('  raices',' '.join(f'{k or "(nada)"}:{c[k]}/{d[k]}' for k,_ in (c+d).most_common(24)));print('  palabras',sorted(((k,c1) for k,c1 in Counter(x[4] for x in P['f58']).most_common(30)),key=lambda x:-x[1]))
