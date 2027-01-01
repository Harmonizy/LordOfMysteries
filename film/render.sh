#!/bin/bash
# render.sh OUT_DIR [shot ...]: renders the shots silently, two at a time. film/shots.json holds each length in frames.
cd "$(dirname "$0")"; export O=$1; shift; mkdir -p "$O"
one(){ n=$(python3 -c "import json;print(dict(json.load(open('shots.json'))['shots'])['$1'])"); node ../.claude/skills/cinematic-3d-video/scripts/render.mjs $1.html --root .. --out "$O/$1.mp4" --size 1080p --fps 24 --crf 14 --workers 2 --end $(python3 -c "print($n/24)") --qa > "$O/$1.log" 2>&1; echo "$1 exit $? $(ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$O/$1.mp4")/$n ${SECONDS}s"; }
export -f one; printf '%s\n' ${@:-$(python3 -c "import json;print(*[s[0] for s in json.load(open('shots.json'))['shots']])")} | xargs -P2 -I{} bash -c 'one {}'
