#!/bin/sh
# Recreates the working layout the pipeline expects (absolute paths under /home/claude).
set -e
R=$(cd "$(dirname "$0")" && pwd)
mkdir -p /home/claude/short/protos /home/claude/short/p3/el
cp "$R"/pipeline/*.py /home/claude/short/
mv /home/claude/short/sheet.py /home/claude/sheet.py
cp "$R"/pipeline/protos/protos.py /home/claude/short/protos/
cp "$R"/assets/lineup.svg /home/claude/lineup.svg
cp "$R"/assets/rooms/* /home/claude/short/p3/
cp "$R"/assets/audio/trap.mp3 /home/claude/short/p3/el/trap.mp3
ffmpeg -loglevel error -y -i /home/claude/short/p3/el/trap.mp3 -ac 2 -ar 44100 /home/claude/short/p3/el/trap.wav
pip install --break-system-packages -q numpy pillow >/dev/null 2>&1 || true
which rsvg-convert >/dev/null || (apt-get install -y -q librsvg2-bin >/dev/null 2>&1 || true)
echo "setup ok"
