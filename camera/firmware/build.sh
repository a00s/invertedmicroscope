#!/bin/bash
set -eu
cd "$(dirname "$0")"
dir="${XDG_CACHE_HOME:-$HOME/.cache}/md500"
mkdir -p "$dir/panel"
zip="$dir/demo.zip"
test -f "$zip" || curl -fL https://files.waveshare.com/wiki/ESP32-S3-Touch-AMOLED-1.43/ESP32-S3-AMOLED-1.43-Demo-V3.zip -o "$zip"
sha256sum -c <<<"0d407137e944059426dd44b34e9c153f058bf6d00d540faf912f7805a33cd67e  $zip"
unzip -jo "$zip" '*/Arduino/examples/07_LVGL_Test/*' -d "$dir/demo" >/dev/null
cp "$dir"/demo/{esp_lcd_sh8601.*,read_lcd_id_bsp.*,lcd_config.h} "$dir/panel/"
cp panel.ino "$dir/panel/"
# Adapt Waveshare V3 initialization tables and bus configuration, without LVGL.
{
 grep '^#include' "$dir/demo/lcd_bsp.h" |grep -Ev 'Arduino|lvgl|demos'
 cat <<'C'
#include "freertos/semphr.h"
#include <string.h>
static SemaphoreHandle_t done;
static bool IRAM_ATTR complete(esp_lcd_panel_io_handle_t io, esp_lcd_panel_io_event_data_t *evt, void *ctx){
 BaseType_t wake=pdFALSE;
 xSemaphoreGiveFromISR(done,&wake);
 return wake==pdTRUE;
}
static esp_lcd_panel_handle_t panel_handle;
C
 sed -n '2,3p;5p;7,38p;40,42p;46,80p' "$dir/demo/lcd_bsp.c" | sed -e 's/ESP_ERROR_CHECK_WITHOUT_ABORT/ESP_ERROR_CHECK/g;s/example_notify_lvgl_flush_ready/complete/g;s/\&disp_drv/NULL/g;s/esp_lcd_panel_handle_t panel_handle = NULL;/done=xSemaphoreCreateBinary();/;s/0xFF}, 1, 0}/0x00}, 1, 0}/'
 cat <<'C'
 // Start with black RAM before enabling emission
 panel_io=io_handle;
}
uint8_t panel_id(void){return READ_LCD_ID;}
void brightness(uint8_t level){
 ESP_ERROR_CHECK(esp_lcd_panel_io_tx_param(panel_io,0x02005100,&level,1));
}
// Only after a single pixel at the same address. Adjacent pixels are black.
void showPixel(int x,int y,uint16_t value){
 static DMA_ATTR uint16_t tile[4];
 memset(tile,0,sizeof(tile));
 tile[2*(y&1)+(x&1)]=value;
 x=(x&~1)+(READ_LCD_ID==SH8601_ID?0:6);
 y&=~1;
 ESP_ERROR_CHECK(esp_lcd_panel_draw_bitmap(panel_handle,x,y,x+2,y+2,tile));
 ESP_ERROR_CHECK(xSemaphoreTake(done,pdMS_TO_TICKS(1000))==pdTRUE?ESP_OK:ESP_ERR_TIMEOUT);
}
void show(uint16_t *pixels){
 int x=READ_LCD_ID==SH8601_ID?0:6;
 static DMA_ATTR uint16_t stripe[466*10];
 for(int y=0;y<466;y+=10){int rows=y>456?466-y:10; memcpy(stripe,pixels+466*y,rows*932);
 ESP_ERROR_CHECK(esp_lcd_panel_draw_bitmap(panel_handle,x,y,x+466,y+rows,stripe));
 ESP_ERROR_CHECK(xSemaphoreTake(done,pdMS_TO_TICKS(1000))==pdTRUE?ESP_OK:ESP_ERR_TIMEOUT);}
}
C
} | sed '/static esp_lcd_panel_handle_t panel_handle;/a static esp_lcd_panel_io_handle_t panel_io;' > "$dir/panel/panel.c"
arduino-cli compile --fqbn esp32:esp32:esp32s3:USBMode=hwcdc,CDCOnBoot=cdc,FlashSize=16M,PSRAM=opi --output-dir "$dir/bin" "$dir/panel"
