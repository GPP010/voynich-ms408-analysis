"""Seccion 21, parte 2: tramos que no se usaron para descubrir las marcas de margen: circulos, radios, etiquetas y parrafos fuera de las ocho zonas."""
from margen20 import *
from escala17 import limpia
SECN={'Z':'Zodiaco','A':'Astro/Cosmo','C':'Astro/Cosmo','P':'Farmaceutica','B':'Balnearia','H':'Botanica','T':'Solo texto','S':'Recetas'}
def loci():
    """todos los tramos de la transcripcion: pagina, hoja, seccion, mano, lengua, clase de tramo, palabras y signos de separacion"""
    _,meta=load();o=[];qb={};an=None
    for l in open(os.path.join(D,'ZL3b-n.txt'),encoding='latin-1'):
        m=re.match(r'^<(f\w+)>\s+<!(.*)>',l)
        if m:qb[m[1]]=re.search(r'\$B=(\w+)',m[2])
        m=re.match(r'^<(f\w+)\.(\w+),(.)(\w)(\w)[^>]*>\s+(.*)$',l)
        if not m:continue
        pg,ln,sg,u,sub,t=m.groups();v=meta[pg];ini='<%>' in t;fin='<$>' in t;t=re.sub(r'<->|<~>','|',t);t=re.sub(r'<[^>]*>','',t)
        while re.search(r'\[[^\[\]]*\]',t):t=re.sub(r'\[([^\[\]:]*)(:[^\[\]]*)?\]',r'\1',t)
        P=re.split(r'([.,|]+)',t.strip());ws=[];sp=[];s='^'
        for i,x in enumerate(P):
            x=x.strip()
            if i%2:s='|' if '|' in x else ',' if ',' in x else '.'
            elif x:ws.append(limpia(x));sp.append(s)
        if ws:b=qb[pg];o.append(dict(page=pg,hoja=v['Q']+(b[1] if b else '?'),sec=v.get('I','?'),mano=v.get('H','-'),lang=v.get('L','-'),tipo=u,sub=u+sub,sg=sg,ini=ini,fin=fin,ws=ws,sep=sp,num=ln))
    return o
def usados():return {(l['page'],tuple(l['ws'])) for L in zonas().values() for l in L}
def tramos():
    """clase de tramo -> lista de tramos. 'parrafo': renglones con margen real fuera de las ocho zonas; 'circulo','radio': texto sin margen de pagina; 'etiqueta': rotulos de una o pocas palabras"""
    U=usados();o=defaultdict(list)
    for l in loci():
        if l['tipo']=='P':
            if (l['page'],tuple(l['ws'])) not in U and l['sub']=='P0' and len(l['ws'])>=3:o['parrafo'].append(l)
        elif l['tipo']=='C' and len(l['ws'])>=3:o['circulo'].append(l)
        elif l['tipo']=='R' and len(l['ws'])>=2:o['radio'].append(l)
        elif l['tipo'] in 'LR' and len(l['ws'])<=3 and sum(len(w)>=2 for w in l['ws'])==len(l['ws']):o['etiqueta'].append(l)
    return dict(o)
if __name__=='__main__':
    T_=tramos()
    for k,L in T_.items():print(k,len(L),'tramos',sum(len(l['ws']) for l in L),'palabras',len({l['page'] for l in L}),'paginas',len({l['hoja'] for l in L}),'hojas |',dict(Counter((SECN.get(l['sec']),l['mano'],l['lang']) for l in L)),'| abren parrafo',sum(l['ini'] for l in L))
    print('largo de etiquetas',Counter(len(l['ws']) for l in T_['etiqueta']))
