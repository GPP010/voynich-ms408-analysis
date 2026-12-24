"""Redraw the figures of REPORT.md with English labels.

The study scripts draw their labels in Spanish and are sealed by SHA-256, so they are not edited.
This wrapper runs them unchanged and translates each text as it is drawn (matplotlib, Pillow, OpenCV),
using figure_labels_en.json. Numbers switch to English decimal and thousands separators.

    python3 english_figures.py                 # every figure
    python3 english_figures.py figura29.py     # only the jobs of one script

Most figure scripts need intermediate files in intermedios/ that are not in the repository (run the
study scripts of that section first). The crop figures also need the Yale images (see ../README.md).
"""
import atexit,glob,json,os,re,runpy,shutil,subprocess,sys
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE)
T25=['El Voynich se agrupa como Piezas con costumbres de página, y apenas repite frases','El Voynich tiene costumbres de página y, además, una memoria muy corta']
F=['f1','f2','f3','f4']
# (script, arguments, extra environment)
JOBS=[(f'figura{n}.py',[],{}) for n in range(13,20)]+[(f'figura{n}.py',F,{}) for n in(20,21,22)]+\
 [('figura23.py',[],{}),('figura24.py',[],{}),('figura25.py',T25,{})]+[(f'figura{n}.py',[],{}) for n in('26','27','28a','28b','29','30','31')]+\
 [('img_figura.py',[],{}),('img_figura30.py',[],{'LOTE':'2'}),('img_figura33.py',[],{}),('img_posterior.py',[],{}),('img_recortes30.py',[],{'LOTE':'2'}),
  ('img_recortes33.py',['1'],{}),('img_recortes33.py',['2'],{'LOTE':'2'}),('img_recortes33.py',['une'],{})]

def run_one(argv):
    """Child process: patch the drawing libraries, then run one study script."""
    labels=json.load(open(os.path.join(HERE,'figure_labels_en.json'),encoding='utf-8'));done=set()
    def numbers(s):return re.sub(r'(?<=\d)[.,](?=\d)',lambda m:',' if m[0]=='.' and re.match(r'\d{3}(?!\d)',s[m.end():]) else '.',s)
    def tr(s):
        if not isinstance(s,str) or not s.strip() or s in done:return s
        if s in labels:r=labels[s]
        elif re.fullmatch(r'P\d\d: [\d,.]+( dudoso)? +\(f\w+, r\.\d+\)',s):r=numbers(s).replace('dudoso','doubtful').replace(', r.',', l.')
        else:r=numbers(s)
        done.add(r);return r
    import matplotlib;matplotlib.use('Agg')
    import matplotlib.text as mt
    set_text=mt.Text.set_text
    mt.Text.set_text=lambda self,t:set_text(self,tr(t))
    from PIL import ImageDraw
    for name in('text','textlength','textbbox','multiline_text'):
        def patched(self,*a,_f=getattr(ImageDraw.ImageDraw,name),_i=0 if name=='textlength' else 1,**k):
            a=list(a)
            if len(a)>_i:a[_i]=tr(a[_i])
            elif 'text' in k:k['text']=tr(k['text'])
            return _f(self,*a,**k)
        setattr(ImageDraw.ImageDraw,name,patched)
    try:
        import cv2
        put=cv2.putText;cv2.putText=lambda im,t,*a,**k:put(im,tr(t).replace('×','x'),*a,**k)
    except ImportError:pass
    sys.argv=argv;sys.path.insert(0,HERE);runpy.run_path(argv[0],run_name='__main__')

def main(only):
    os.chdir(HERE);before={p:os.path.getmtime(p) for p in glob.glob(os.path.join(ROOT,'*.png'))};failed=[]
    for script,args,env in JOBS:
        if only and script not in only:continue
        p=subprocess.run([sys.executable,'-B',__file__,'--one',script,*args],env={**os.environ,'LOTE':'',**env},capture_output=True,text=True)
        print(script,*(a for a in args if len(a)<6),'ok' if p.returncode==0 else 'FAILED',flush=True)
        if p.returncode:failed.append((script,(p.stderr.strip().splitlines() or ['?'])[-1]))
    # the scripts save next to the repository root: move what they wrote into figures/
    for p in glob.glob(os.path.join(ROOT,'*.png')):
        if before.get(p)!=os.path.getmtime(p):shutil.move(p,os.path.join(ROOT,'figures',os.path.basename(p)))
    for s,e in failed:print('failed:',s,'->',e)
    return 1 if failed else 0

if __name__=='__main__':
    if sys.argv[1:2]==['--one']:run_one(sys.argv[2:])
    else:sys.exit(main(sys.argv[1:]))
