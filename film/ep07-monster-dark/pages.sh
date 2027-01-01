#!/bin/bash
# The tarot cards, the bottles and the end card (same code as Noah's and Mira's), 12 pictures a second. pages.sh SHOTS_DIR
cd "$(dirname "$0")"; for n in s04-card s35-bottles s36-robot s38-end; do node ../../.claude/skills/cinematic-3d-video/scripts/render.mjs pages/$n.html --root ../.. --out "$1/$n.mp4" --size 1080p --fps 12 --crf 14 --workers 2; done
