import os, threading, time, secrets, re
from pathlib import Path
import serial
from patterns import render

def panel_port():
    config=Path(__file__).resolve().parent/'profiles'/'panel-port'
    port=os.getenv('MDLAB_PORT') or (config.read_text().strip() if config.is_file() else '')
    if port:
        return Path(port)
    devices=list(Path('/dev/serial/by-id').glob('usb-Espressif_USB_JTAG_serial_debug_unit_*-if00'))
    return devices[0] if len(devices)==1 else None


class DisplayController:
    def __init__(self):
        self.lock=threading.RLock()
        self.link=None
        self.last={}
        self.status='Aguardando MDLAB1'
        self.heartbeat=0
        self.keep_sent=0

    def disconnect(self):
        with self.lock:
            if self.link: self.link.close()
            self.link=None
            self.last={}
            self.status='Desconectado'

    def receive(self,exp,timeout=3):
        deadline=time.monotonic()+timeout
        while time.monotonic()<deadline:
            line=self.link.readline().decode('ascii','ignore').strip()
            if re.fullmatch(exp,line): return line.split()
        raise TimeoutError('Sem confirmação MDLAB1')

    def connect(self):
        with self.lock:
            if self.link: return
            try:
                port=panel_port()
                if not port: raise OSError('Defina MDLAB_PORT para selecionar o painel')
                self.link=serial.Serial(str(port),115200,timeout=.2,write_timeout=6,exclusive=True)
                self.model=self.receive('MDLAB1 466 466 [a-fA-F0-9]{2}')[-1]
                self.status='MDLAB1 · ID '+self.model
            except Exception:
                self.disconnect()
                raise

    def monitor(self):
        while True:
            try:
                with self.lock:
                    self.connect()
                    self.receive('MDLAB1 466 466 '+self.model,2)
                    if time.monotonic()-self.heartbeat<5:
                        self.link.write(b'KEEP\n')
                        self.keep_sent=time.monotonic()
            except OSError:
                self.disconnect()
            time.sleep(2)

    def get_status(self):
        port=panel_port()
        return dict(expired=time.monotonic()-self.keep_sent>15,usb=bool(port and port.exists()),connected=bool(self.link and self.link.is_open and self.status.startswith('MDLAB')),status=self.status,last=self.last)

    def display_frame(self,p):
        t=time.monotonic()
        _,args,data=render(p)
        with self.lock:
            self.connect()
            try:
                uid=secrets.randbits(31)
                start=time.monotonic()
                self.link.write(('M %d %s %d %d %d %d %d\n'%(uid,*args)).encode())
                self.receive(f'ACK {uid}')
                ack=time.monotonic()
                if args[0]=='B':
                    payload=data.tobytes()
                    for pos in range(0,len(payload),4096):
                        if pos: self.receive(f'NEXT {uid} {pos}')
                        self.link.write(payload[pos:pos+4096])
                _,_,gen,flush=self.receive(fr'DONE {uid} \d+ \d+',6)
                end=time.monotonic()
                self.heartbeat=self.keep_sent=end
                self.last=dict(id=uid,pattern=p,ack_ms=(ack-start)*1000,total_ms=(end-start)*1000,
                    prepare_ms=(start-t)*1000,device_us=int(gen),qspi_us=int(flush),done=end)
                return self.last
            except OSError:
                self.disconnect()
                raise

    def clear(self): return self.display_frame({'k':1})
    stop=clear
    draw_pattern=display_frame
    def get_resolution(self): return (466,466)
    def get_device_info(self): return dict(self.get_status(),resolution=self.get_resolution(),format='RGB565')
    def wait_until_ready(self): self.connect()
    def set_brightness(self,level): return self.display_frame(dict(self.last.get('pattern',{'k':1}),level=level))
    def fill(self,R,G,B): return self.display_frame(dict(k=5,x=233,y=233,r=466,R=R,G=G,B=B))
    def draw_pixel(self,x,y,**kw): return self.display_frame(dict(k=3,x=x,y=y,**kw))
    def draw_disk(self,x,y,r,**kw): return self.display_frame(dict(k=5,x=x,y=y,r=r,**kw))
    def draw_annulus(self,x,y,inner,r,**kw): return self.display_frame(dict(k=6,x=x,y=y,inner=inner,r=r,**kw))
    def draw_circle(self,x,y,r,**kw): return self.draw_annulus(x,y,max(0,r-1),r,**kw)
    def draw_sector(self,x,y,r,angle,end,**kw): return self.display_frame(dict(k=12,x=x,y=y,r=r,angle=angle,end=end,**kw))
