#!/bin/bash
# Contact sheet of rendered shots, to check the motion before joining. film/sheet.sh SHOTS_DIR OUT.jpg COLUMNS PICTURES_PER_SECOND shot [shot ...]
d=$1; o=$2; c=$3; r=$4; shift 4; T=$(mktemp -d); i=0
for f in "$@"; do i=$((i+1)); ffmpeg -v error -y -i "$d/$f.mp4" -vf "fps=$r,scale=384:-1,drawtext=text='$f %{pts\:flt}':fontsize=18:fontcolor=yellow:box=1:boxcolor=black@.6" "$T/$(printf %02d $i)_%03d.png"; done
n=$(ls "$T" | wc -l); ffmpeg -v error -y -pattern_type glob -i "$T/*.png" -vf "tile=${c}x$(( (n+c-1)/c ))" -frames:v 1 -update 1 "$o"; rm -rf "$T"
