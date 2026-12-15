"""Visualizador local da MD500. Requer FFmpeg e Pillow."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread, Condition
from subprocess import Popen, PIPE
from io import BytesIO
from PIL import Image
import time, json,base64
from display import DisplayController
from controls import controls,auto_exposure,preview_mode
from patterns import render,names
from map_history import reports,with_history

panel=DisplayController()
stamp=0
image=None


device = next(Path('/dev/v4l/by-id').glob('usb-Sonix*USB_2.0_Camera*index0'))
page = Path(__file__).with_name('index.html')
ready = Condition()
sequence = 0
frame = None

def capture():
    global sequence, frame, stamp, image
    command = ['ffmpeg','-nostdin','-loglevel','error','-f','v4l2',
               '-input_format','yuyv422','-video_size','2592x1944','-i',str(device),
               '-vf','scale=in_range=full','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-']
    while True:
        with Popen(command, stdout=PIPE) as process:
            size = 2592*1944*3
            while len(data := process.stdout.read(size)) == size:
                img = Image.frombytes('RGB',(2592,1944),data)
                buf = BytesIO()
                img.save(buf,'BMP')
                with ready:
                    stamp=time.monotonic()
                    image=img
                    sequence += 1
                    frame = buf.getvalue()
                    ready.notify_all()
        time.sleep(2)

from acquisition import Acquisition,ROOT,validated,process

def fresh(prev,cutoff):
    with ready:
        if not ready.wait_for(lambda: sequence>prev and stamp>cutoff,8):
            raise TimeoutError('Sem quadro novo da MD500')
        return sequence,stamp,image

job=Acquisition(panel,device,fresh)

class Viewer(BaseHTTPRequestHandler):
    def reply(self,obj,code=200):
        body=json.dumps(obj,allow_nan=False).encode()
        self.send_response(code)
        self.send_header('Content-Type','application/json')
        self.send_header('Content-Length',str(len(body)))
        self.send_header('Cache-Control','no-store')
        self.end_headers()
        try: self.wfile.write(body)
        except (BrokenPipeError,ConnectionResetError): pass

    def do_POST(self):
        host=self.headers.get('Host')
        if host not in ('127.0.0.1:8765','localhost:8765') or self.headers.get('Origin')!='http://'+host or self.headers.get('Content-Type')!='application/json':
            return self.send_error(403)
        try:
            length=int(self.headers['Content-Length'])
            if not 0<length<65536: raise ValueError('Tamanho')
            p=json.loads(self.rfile.read(length))
            if self.path=='/pixel-color':
                if not job.gate.acquire(False): raise ValueError('Aquisição ativa')
                try:
                    last=panel.last
                    point=last.get('pattern',{})
                    if point.get('k')!=3 or not last or last['id']!=p.get('id'):
                        raise ValueError('O ponto mudou. Confira o AMOLED.')
                    color=p.get('color')
                    if color not in ('R','G','B','RGB'): raise ValueError('Cor inválida')
                    rgb={key:255 if key in color else 0 for key in 'RGB'}
                    return self.reply(panel.display_frame(dict(point,**rgb)))
                finally: job.gate.release()
            if self.path=='/pattern':
                img,_,_=render(p)
                output=BytesIO()
                Image.fromarray(img).save(output,'PNG')
                info={}
                if p.get('send'):
                    if not job.gate.acquire(False):
                        if p.get('k')==1: job.cancel.set()
                        raise ValueError('Aquisição ativa')
                    try:
                        if int(p.get('k',0))==2: preview_mode(device,False)
                        info=panel.display_frame(p)
                        if int(p.get('k',0))==3: preview_mode(device,True)
                    finally: job.gate.release()
                return self.reply(dict(preview=base64.b64encode(output.getvalue()).decode(),info=info))
            if self.path=='/adjust':
                if not job.gate.acquire(False): raise ValueError('Aquisição ativa')
                try: result=auto_exposure(device,fresh,None if p.get("led") is True else panel)
                finally: job.gate.release()
                return self.reply(result)
            if self.path=='/run':
                return self.reply(dict(token=job.start(p)))
            if self.path=='/cancel':
                job.cancel.set()
                return self.reply({})
            if self.path=='/pause':
                job.pause=not job.pause
                return self.reply({})
            if self.path=='/process':
                folder=validated(p['name'])
                result=process(folder,json.loads((folder/'acquisition.json').read_text()))
                return self.reply(dict(result=result))
            if self.path=='/keep':
                panel.heartbeat=time.monotonic()
                return self.reply({})
            return self.send_error(404)
        except Exception as e:
            self.reply(dict(error=str(e)),400)

    def do_GET(self):
        if self.headers.get('Host') not in ('127.0.0.1:8765','localhost:8765'):
            return self.send_error(403)
        if self.path=='/panel':
            s=panel.get_status()
            last=s['last']
            return self.reply(dict(connected=s['connected'],expired=s['expired'],id=last.get('id'),p=last.get('pattern'),ms=last.get('total_ms')))
        if self.path=='/status':
            try: c=controls(device)
            except OSError: c={}
            return self.reply(dict(reports=reports(ROOT),explorations=sorted([f.parents[2].name for f in ROOT.glob('*/reconstruction/explore/index.html')],reverse=True),volumes=sorted([f.parents[2].name for f in ROOT.glob("*/reconstruction/angular-v2/index.html")],reverse=True),job=job.status,paused=job.pause,history=sorted([f.name for f in ROOT.glob("*") if f.is_dir()],reverse=True),panel=panel.get_status(),camera=c,names=names,age=time.monotonic()-stamp))
        if self.path.startswith('/results/'):
            f=(ROOT/self.path[9:]).resolve()
            archive=f.name=='celula.zip' and f.parent.name=='explore'
            if not f.is_relative_to(ROOT.resolve()) or not f.is_file() or (not archive and f.suffix not in ('.png','.json','.html','.glb')): return self.send_error(404)
            body=f.read_bytes()
            if f.name=='index.html' and f.parent.name in ('angular-v2','explore'):
                body=with_history(body,ROOT,self.path)
            mime={'.png':'image/png','.json':'application/json','.html':'text/html; charset=utf-8',
                  '.glb':'model/gltf-binary','.zip':'application/zip'}[f.suffix]
        elif self.path in ('/lab.js','/lab.css','/science.js'):
            body=(page.parent/self.path[1:]).read_bytes()
            mime='text/css' if self.path.endswith('css') else 'text/javascript'
        elif self.path == '/':
            body, mime = page.read_bytes(), 'text/html; charset=utf-8'
        elif self.path.startswith('/frame?'):
            with ready:
                if not ready.wait_for(lambda: frame and str(sequence) != self.path[7:], 6):
                    return self.send_error(503)
                body, mime, number, ts = frame, 'image/bmp', sequence, stamp
        else:
            return self.send_error(404)
        self.send_response(200)
        if mime == 'image/bmp':
            self.send_header('X-Frame',str(number))
            self.send_header('X-Received',str(ts))
        self.send_header('Cross-Origin-Resource-Policy','same-origin')
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Type',mime)
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        try: self.wfile.write(body)
        except (BrokenPipeError,ConnectionResetError): pass

    def log_request(self,*args):
        pass

if __name__ == '__main__':
    server = ThreadingHTTPServer(('127.0.0.1',8765),Viewer)
    Thread(target=capture,daemon=True).start()
    print('http://127.0.0.1:8765',flush=True)
    Thread(target=panel.monitor,daemon=True).start()
    server.serve_forever()
