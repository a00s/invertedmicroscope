#include <Arduino.h>
extern "C" {
void lcd_lvgl_Init(void);
uint8_t panel_id(void);
void brightness(uint8_t level);
void show(uint16_t *pixels);
void showPixel(int x,int y,uint16_t value);
}
constexpr int N=466, count=N*N;
uint16_t *buf;
uint32_t last;
bool lit=false;
void setup(){
 Serial.setRxBufferSize(8192);
 Serial.begin(115200);
 Serial.setTimeout(2000);
 buf=(uint16_t*)ps_calloc(count,2);
 if(!buf) abort();
 lcd_lvgl_Init();
 show(buf);
}
void loop(){
 static uint32_t announce=0;
 if(lit && millis()-last>15000){brightness(0);lit=false;}
 if(millis()-announce>750){
   Serial.printf("MDLAB1 466 466 %02x\n",panel_id()); announce=millis();
 }
 if(!Serial.available()){delay(2);return;}
 String cmd=Serial.readStringUntil('\n');
 if(cmd=="KEEP"){last=millis();return;}
 unsigned id;
 int level,x,y,r,color;
 char mode;
 if(sscanf(cmd.c_str(),"M %u %c %d %d %d %d %d",&id,&mode,&level,&x,&y,&r,&color)!=7 ||
   level<0 || level>255 || x<0 || x>=N || y<0 || y>=N || r<0 || r>700 ||
   color<0 || color>65535 || !strchr("DFBHVhv",mode))return;
 Serial.printf("ACK %u\n",id);
 uint32_t start=micros();
 static int px=-1,py=-1;
 bool single=mode=='D' && r==0;
 bool patch=single && x==px && y==py;
 px=single?x:-1; py=single?y:-1;
 if(patch){
   buf[y*N+x]=__builtin_bswap16((uint16_t)color);
 }else if(mode=='B'){
   for(int pos=0;pos<count*2;){
     int size=min(4096,count*2-pos);
     if(Serial.readBytes((uint8_t*)buf+pos,size)!=size){Serial.printf("ERR %u\n",id);return;}
     pos+=size;
     if(pos<count*2) Serial.printf("NEXT %u %d\n",id,pos);
   }
 }else{
   uint16_t c=__builtin_bswap16((uint16_t)color);
   for(int j=0;j<N;j++)for(int i=0;i<N;i++)
     buf[j*N+i]=(mode=='F'||(mode=='D' && sq(i-x)+sq(j-y)<=r*r)||
       (mode=='H' && abs(j-y)<=r)||(mode=='V' && abs(i-x)<=r)||
       (mode=='h' && j<y)||(mode=='v' && i<x))?c:0;
 }
 uint32_t sent=micros();
 if(patch) showPixel(x,y,buf[y*N+x]); else show(buf);
 brightness(level);
 last=millis();lit=level>0;
 Serial.printf("DONE %u %lu %lu\n",id,(unsigned long)(sent-start),(unsigned long)(micros()-sent));
}
