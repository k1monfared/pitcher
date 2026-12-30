import json,glob,os,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
os.makedirs('stills',exist_ok=True); J=[]
for f in sorted(glob.glob('raw/*-[1-5]-*.json')):
    m=json.load(open(f)); n=m['name']; c=[x[0] for x in m['caps']]+[m['end']]
    for i in range(len(c)-1): J.append((n,i+1,max(c[i]+.2,c[i+1]-.35)))
def g(j): subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',f'{j[2]:.2f}','-i',f'out/{j[0]}.mp4','-frames:v','1',f'stills/{j[0]}_{j[1]}.png'],check=True)
list(ThreadPoolExecutor(4).map(g,J))
for app in ('pitcher','metronome','imgedt'):
    names=sorted({j[0] for j in J if j[0].startswith(app)})
    s=Image.new('RGB',(7*250,len(names)*444))
    for r,n in enumerate(names):
        for j in J:
            if j[0]==n: s.paste(Image.open(f'stills/{n}_{j[1]}.png').convert('RGB').resize((248,441)),((j[1]-1)*250,r*444))
    s.save(f'raw/st-{app}.png')
