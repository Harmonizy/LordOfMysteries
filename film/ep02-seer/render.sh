#!/bin/bash
# render.sh OUT_DIR [shot ...]: renders the shots silently, two at a time.
cd "$(dirname "$0")"; export O=$1; shift; mkdir -p "$O"; python3 pages.py
one(){ n=$(python3 -c "import json;S=json.load(open('shots.json'))['starts'];i=[s[0] for s in S].index('$1');print(round((S[i+1][1]-S[i][1])*24))"); node ../../.claude/skills/cinematic-3d-video/scripts/render.mjs $1.html --root ../.. --out "$O/$1.mp4" --size 1080p --fps 24 --crf 14 --workers 2 --end $(python3 -c "print($n/24)") --qa > "$O/$1.log" 2>&1; echo "$1 exit $? $(ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$O/$1.mp4")/$n ${SECONDS}s"; }
export -f one; printf '%s\n' ${@:-$(python3 -c "import json;print(*[s[0] for s in json.load(open('shots.json'))['starts'][:-1]])")} | xargs -P2 -I{} bash -c 'one {}'
