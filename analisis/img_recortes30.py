"""Recortes de control del lote nuevo, elegidos por percentil (no a mano)."""
from img_contrastes import *
from img_ver import IMS,lee
import cv2
FI=[('y','o'),('y','l'),('y','a'),('y','k'),('n','o'),('n','a'),('o','l')];T=[]
for a,b in FI:
    z=sorted([q for q in esp if q['a']==a and q['b']==b and np.isfinite(q['g']['Dnuc'])],key=lambda q:(q['g']['Dnuc'],q['p'],q['n'],q['j']));m=np.median([q['g']['Dnuc'] for q in z]);h=np.full((172,150,3),255,np.uint8);cv2.putText(h,f'{a} | {b}',(14,64),0,1.1,(30,30,30),2,cv2.LINE_AA);cv2.putText(h,f'n = {len(z)}',(14,94),0,.55,(90,90,90),1,cv2.LINE_AA);cv2.putText(h,f'mediana {m:.2f}'.replace('.',','),(14,118),0,.5,(90,90,90),1,cv2.LINE_AA);F=[h]
    for pc in(10,30,50,70,90):
        q=z[int(round(pc/100*(len(z)-1)))];u=R[q['u']];im=IMS.setdefault(u['p'],lee(u['p']));x=q['x']+u['x0'];y=int(u['Y'][min(q['x'],len(u['Y'])-1)]);c=cv2.copyMakeBorder(im,80,80,140,140,cv2.BORDER_REPLICATE)[y+80-46:y+80+40,x+140-100:x+140+100];c=cv2.resize(c,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC)
        s=np.full((43,300,3),255,np.uint8);w=q['Dnuc']*1.5/2;cv2.rectangle(s,(int(150-w),5),(int(150+w),10),(214,120,42),-1);d='?' if q['e']==2 else '';cv2.putText(s,f"P{pc}: {q['g']['Dnuc']:.2f}{' dudoso' if d else ''}  ({q['p']}, r.{q['n']})".replace('.',',',1),(6,33),0,.5,(60,60,60),1,cv2.LINE_AA);F.append(cv2.copyMakeBorder(np.vstack([c,s]),0,0,6,0,cv2.BORDER_CONSTANT,value=(255,255,255)))
    T.append(np.hstack(F))
v=np.vstack(T);t=np.full((52,v.shape[1],3),255,np.uint8);cv2.putText(t,'Folios nuevos: espacios por percentil (P10 a P90). Barra azul = hueco medido en la franja central, en anchos de signo',(14,32),0,.72,(30,30,30),1,cv2.LINE_AA);cv2.imwrite('../recortes_letra_siguiente.png',np.vstack([t,v]));print(v.shape)
