#!/bin/bash
# The tarot cards and the end card (same code as of every film), 12 pictures a second. pages.sh SHOTS_DIR
cd "$(dirname "$0")"; mkdir -p "$1"; for n in s06-card s38-card8 s40-end; do node ../../.claude/skills/cinematic-3d-video/scripts/render.mjs pages/$n.html --root ../.. --out "$1/$n.mp4" --size 1080p --fps 12 --crf 14 --workers 2; done
