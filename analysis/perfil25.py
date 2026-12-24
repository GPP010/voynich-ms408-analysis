"""Seccion 25, POSTERIOR al sello: perfiles por nivel y distancia de todos los modelos, y homofonos"""
from juicio25 import *
C=carga();Z,res,B=pickle.load(open(INT+'voy25.pkl','rb'))
for v in 'AB':
    print(v,'VOYNICH'.ljust(38),np.round(res[v][0]['_perfil'],2),np.round(np.log2(res[v][0]['_dist'][1:]),2),'Heaps',np.round(res[v][0]['_heaps'],2),'tipos',res[v][0]['_tipos'],'una vez',np.round(res[v][0]['_hapax'],2))
    for m in PRI+SEC_:
        G=[M for (a,b,_),M in C.items() if a==m and b==v];f=lambda k,h=lambda x:x:np.round(np.mean([h(np.array(g[k])) for g in G],0),2);print(v,MODN[m].ljust(38),f('_perfil'),f('_dist',lambda x:np.log2(np.maximum(x[1:],.05))),'Heaps',f('_heaps'),'tipos',f('_tipos').astype(int),'una vez',f('_hapax'))
    for m in('hom3','rell50','nbpc','pag','timm'):
        G=np.array([[M[x] for x in NOM] for (a,b,_),M in C.items() if a==m and b==v]);o=[res[v][0][x] for x in NOM];print('   ',m,'% de textos por debajo del Voynich:',{x[:3]:int(100*np.mean(G[:,i]<o[i])) for i,x in enumerate(NOM)})
