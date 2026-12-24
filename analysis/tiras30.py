"""Seccion 30: desenrolla las ruedas del Zodiaco en tiras y pone, por la hora de la transliteracion, un numero a cada rotulo. No muestra ni usa el texto del rotulo."""
import re,sys,os,glob,json,random,numpy as np
from PIL import Image,ImageDraw,ImageFont
from inventario30 import lee,ZOD
IM=os.path.expanduser('~/Downloads/manuscrito voynich/imagenes/');F=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',26)
# imagen, centro x, y, radio del anillo de texto exterior, radio maximo relativo
RU={'f70v2':(1006200,2012,1727,1340,1.05),'f70v1':(1006201,1697,1685,1105,1.05),'f71r':(1006202,1285,1776,1180,1.05),'f71v':(1006203,1419,1419,952,1.05),'f72r1':(1006203,3252,1381,928,1.05),'f72r2':(1006203,5143,1452,880,1.42),'f72r3':(1006203,7048,1476,1090,1.05),'f72v3':(1006204,2275,1775,1230,1.12),'f72v2':(1006204,4610,1775,1175,1.05),'f72v1':(1006205,1690,1700,1220,1.05),'f73r':(1006206,1272,1720,970,1.48),'f73v':(1006207,1668,1720,1000,1.48)}
def marcas():
    """(pagina, numero de la transliteracion, grupo, grados desde las 12 en el sentido del reloj)"""
    o={p:[] for p in ZOD};g='';k=-1
    for l in lee():
        if l['p'] in ZOD and l['t'][0]=='L':
            if l['e']=='@':g=l['c'];k+=1
            m=re.search(r'<!(\d\d):(\d\d)',l['x']);o[l['p']].append((l['n'],k,('int' if 'nner' in g else 'sup' if 'op' in g.split()[0:1] or 'Top' in g else 'est' if 'star' in g else 'med' if 'iddle' in g else 'ext'),(int(m[1])%12*30+int(m[2])/2) if m else None))
    return o
C={}
def abre(i):
    if i not in C:C[i]=np.asarray(Image.open(glob.glob(IM+f'*_{i}.jpg')[0]).convert('RGB'))
    return C[i]
def tira(p,a0,a1,an=1250,r0=.24):
    i,cx,cy,R,rm=RU[p];rm=rm if rm<1.2 or a0%360>310 or a0%360<20 or a1%360<20 or a1%360>310 else 1.05;A=abre(i);s=np.radians(a1-a0)*.72*R/an;h=int((rm-r0)*R/s);t=np.radians(a0+(np.arange(an)+.5)/an*(a1-a0));r=rm*R-(np.arange(h)+.5)*s
    x=(cx+r[:,None]*np.sin(t)).round().astype(int);y=(cy-r[:,None]*np.cos(t)).round().astype(int);ok=(x>=0)&(y>=0)&(x<A.shape[1])&(y<A.shape[0]);B=np.zeros((h,an,3),np.uint8);B[ok]=A[y[ok],x[ok]];return Image.fromarray(B)
def lamina(L,sale,mk):
    T=[]
    for c,(p,a0) in L:
        a1=a0+100;im=tira(p,a0,a1);W=Image.new('RGB',(im.width,im.height+64),'white');W.paste(im,(0,32));d=ImageDraw.Draw(W);d.text((2,1),c,fill='red',font=F)
        for n,k,g,a in mk[p]:
            if a is None or g=='est':continue
            for q in(a,a+360,a-360):
                if a0<=q<=a1:
                    x=(q-a0)/100*im.width;y=0 if g in('ext','sup') else 34 if g=='med' else W.height-30;d.text((x-14,y),n,fill={'ext':'blue','sup':'purple','med':'green','int':'black'}[g],font=F)
        T.append(W)
    W=Image.new('RGB',(max(i.width for i in T),sum(i.height+6 for i in T)));y=0
    for i in T:W.paste(i,(0,y));y+=i.height+6
    W.save(sale,quality=88);return W.size
if __name__=='__main__':
    SP=sys.argv[1];pas=int(sys.argv[2]);mk=marcas();r=random.Random(3000+pas);q=[(p,a+(-5 if pas==1 else 38)) for p in ZOD for a in(0,90,180,270)];P=ZOD[:];r.shuffle(P);q=[x for p in P for x in q if x[0]==p]
    for i in range(0,48,2):print(i//2,[x for x in q[i:i+2]],lamina([(f'{pas}.{i+j+1}',x) for j,x in enumerate(q[i:i+2])],f'{SP}/t{pas}_{i//2:02d}.jpg',mk))
