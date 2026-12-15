"""Portable snapshot of a finished map, with GLB files and numeric values."""
from pathlib import Path
import json, csv, zipfile, struct
import numpy as np

def archive(root):
    o=root/'reconstruction'/'explore'
    raw=(o/'live.json').read_text()
    d=json.loads(raw)
    html=(o/'index.html').read_text()
    html=html.replace('<a id="zip" href="celula.zip" download>Baixar conjunto offline</a>','')
    pre=html.index(" let j=await (await fetch('/status'")
    end=html.index(' const lastLayer=',pre)
    html=html[:pre]+" $('run').textContent='Cópia local · aquisição concluída'\n d="+raw.replace('<','\\u003c')+'\n'+html[end:]
    html=html.replace('tick();setInterval(tick,4000)','tick()')
    (o/'celula.html').write_text(html)
    tables=np.load(o/'layers.npz')
    meta=json.loads((root/'metadata.json').read_text())['config']
    with (o/'posicoes.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['x_sensor_px','y_sensor_px',*tables.files])
        roi=np.load(o/'analysis.npz')['mask']
        values=list(tables.values())
        for y,x in zip(*np.where(roi)):
            writer.writerow([x+meta['left'],y+meta['top']]+[round(float(t[y,x]),4) if np.isfinite(t[y,x]) else '' for t in values])
    with zipfile.ZipFile(o/'celula.zip','w',zipfile.ZIP_DEFLATED) as z:
        for name in ('celula.html','posicoes.csv','sintese.png','media.png','quality.json','offsets.json'):
            z.write(o/name,name)
        for k,r in d['layers'].items():
            file=o/r['file']
            content=file.read_bytes()
            magic,version,size,chunk=struct.unpack('<4sIII',content[:16])
            assert magic==b'glTF' and version==2 and size==len(content)
            header=json.loads(content[20:20+chunk])
            assert header['extras']['zScale']==1
            color=header['bufferViews'][1]
            colors=np.frombuffer(content,offset=28+chunk+color['byteOffset'],dtype='<f4',count=color['byteLength']//4).reshape(-1,3)
            assert np.all(colors==colors[0])
            assert colors.shape[0]==np.isfinite(tables[k]).sum()
            z.write(file,file.name)
        z.writestr('LEIA-ME.txt','Abra celula.html com os arquivos extraídos. Os modelos GLB guardam o deslocamento aparente em escala relativa 1:1, sem escala física. Os números do CSV são deslocamentos residuais em pixels de imagem. Células em branco indicam valores rejeitados. Cada ponto é estimado a partir de uma vizinhança.\n\n'+'\n'.join(k+' — '+v['file'] for k,v in d['layers'].items()))
    with zipfile.ZipFile(o/'celula.zip') as z:assert z.testzip() is None

if __name__=='__main__':
    import sys
    archive(Path(sys.argv[1]))
