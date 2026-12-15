"""Last validated MD500 group settings, in 0.1 ms units."""
import json
from pathlib import Path

FILE=Path(__file__).parent/'profiles'/'exposure-v1.json'

def key(name,green,level,gain):
    return f"MD500:{name}:{'G' if green else 'RGB'}:{level}:{gain}"

def read(path=FILE):
    try:
        data=json.loads(path.read_text())
        return data if isinstance(data,dict) else {}
    except (OSError,ValueError):
        return {}

def start(profile,initial,limit,path=FILE):
    row=read(path).get(profile)
    if isinstance(row,dict) and type(row.get('next')) is int and 1<=row['next']<=5000:
        return min(row['next'],limit),True
    return min(initial,limit),False

def remember(profile,records,run,path=FILE):
    data=read(path)
    samples={}
    for r in records:
        if r.get('rejected') or r['pattern']['k']==1:continue
        samples[r['pattern']['label']]=dict(peak=max(f['peak995'] for f in r['frames']),
                                            clip=max(f['clipped'] for f in r['frames']))
    if not samples:return
    peak=max(v['peak'] for v in samples.values())
    clip=max(v['clip'] for v in samples.values())
    if clip>=.01 or peak<10:return
    exp=records[-1]['controls']['exposure']
    factor=.92 if clip>=.001 or peak>225 else 1.08 if peak<165 else 1
    row=dict(run=run,exposure=exp,peak=peak,clip=clip,samples=samples,
             next=max(1,min(5000,round(exp*factor))))
    data[profile]=row
    path.parent.mkdir(exist_ok=True,parents=True)
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,indent=2,allow_nan=False))
    tmp.replace(path)
    return row
