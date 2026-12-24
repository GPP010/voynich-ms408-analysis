"""Lote propuesto y potencia prudente: efecto a la mitad y error tipico x1,5 (los casos de un folio se parecen entre si)."""
from a28_muestra2 import *
import glob
from PIL import Image
if __name__=='__main__':
    im=glob.glob(os.path.expanduser('~/Downloads/manuscrito voynich/imagenes/*.jpg'));bp=[os.path.getsize(f)/np.prod(Image.open(f).size) for f in im];print('MB por Mpx en los 8 medidos: media %.3f min %.3f max %.3f'%tuple(x(bp) for x in(np.mean,min,max)))
    R=cuenta();Y=yale();ea=lambda S:sum((R[p]['c'] for p in S),Counter())
    L={'reducido 10':(['f58r','f1r','f56r','f8r','f21v'],['f76r','f75r','f104r','f111r','f48v']),'propuesto 12':(['f58r','f1r','f56r','f8r','f21v','f99v'],['f76r','f75r','f104r','f108r','f111r','f48v'])}
    def pz(d,s1,n1,s2,n2,e,k):return POT(z(d*e,s1,n1*.94,s2,n2*.94)/k)
    def P(c,e,k):return {t:round(float(pz(DIF[t],*x,e,k)),2) for t,x in dict(ya=(SD['a'],c['y|a'],SD['o'],c['y|o']),yk=(SD['k'],c['y|k'],SD['o'],c['y|o']),yl=(SD['l'],c['y|l'],SD['o'],c['y|o']),na=(SD['na'],c['n|a'],SD['no'],c['n|o']),ol=(SD['ol'],c['ol'],SD['xl'],c['xl'])).items()}
    for n,(a,b) in L.items():
        px=sum(Y[p][1] for p in a+b);print('\nLOTE',n,'MB %.1f (%.1f-%.1f)'%tuple(px*x(bp)/1e6 for x in(np.mean,min,max)))
        for p in a+b:r=R[p];print(' ',p.ljust(6),r['v'],r['h'],r['s'].ljust(13),Y[p][0],'%.2f'%(Y[p][1]*np.mean(bp)/1e6),str(r['c']['lin']).rjust(3),*[f"{x} {r['c'][x]}" for x in K if r['c'][x]])
        for t,S in(('A',a),('B',b),('todo',a+b)):
            c=ea(S);print('  ',t,'lin',c['lin'],{x:c[x] for x in K});print('     potencia efecto entero, error x1,5',P(c,1,1.5),'| mitad, x1,5',P(c,.5,1.5))
