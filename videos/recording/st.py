import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
def one(n):
    d=json.load(open(f"raw/{n}.json")); c=[x[0] for x in d["caps"]]+[d["end"]]; out=[]
    for i in range(len(c)-1):
        subprocess.run(["nice","ffmpeg","-loglevel","error","-y","-threads","2","-ss",f"{c[i+1]-.25:.2f}","-i",f"out/{n}.mp4","-frames:v","1",f"stills/{n}-{i+1}.png"]); out.append(f"stills/{n}-{i+1}.png")
    subprocess.run(["convert"]+out+["-resize","300x","+append",f"raw/st-{n}.png"])
with ThreadPoolExecutor(3) as p: list(p.map(one,sys.argv[1:]))
