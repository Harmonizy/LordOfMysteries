#!/bin/bash
# The tarot cards, the bottles and the end card (same code as Noah's, Mira's and Nyx's), 12 pictures a second. pages.sh SHOTS_DIR
cd "$(dirname "$0")"; mkdir -p "$1"; for n in s05-card s32-bottles s34-card8 s36-end; do node ../../.claude/skills/cinematic-3d-video/scripts/render.mjs pages/$n.html --root ../.. --out "$1/$n.mp4" --size 1080p --fps 12 --crf 14 --workers 2; done
