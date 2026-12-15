#!/bin/bash
set -eu
cd "$(dirname "$0")"
exec "$HOME/.local/share/mdlab/bin/python" servidor.py
