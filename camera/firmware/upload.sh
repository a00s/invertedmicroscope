#!/bin/bash
set -eu
config="$(dirname "$0")/../profiles/panel-port"
if [[ -z "${MDLAB_PORT:-}" && -f "$config" ]]; then
  MDLAB_PORT=$(cat "$config")
fi
: "${MDLAB_PORT:?Defina MDLAB_PORT com o caminho serial da placa}"
(cd ~/.local/share/mdbackup && sha256sum -c original.sha256)
cd "${XDG_CACHE_HOME:-$HOME/.cache}/md500/bin"
~/.local/share/mdlab/bin/esptool --chip esp32s3 --port "$MDLAB_PORT" -b 921600 write-flash 0 panel.ino.bootloader.bin 0x8000 panel.ino.partitions.bin 0xe000 ~/.arduino15/packages/esp32/hardware/esp32/3.2.0/tools/partitions/boot_app0.bin 0x10000 panel.ino.bin
