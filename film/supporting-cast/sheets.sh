#!/bin/bash
# sheets.sh OUT_DIR [who...]: character sheets as PNG, everyone.png with all of them, extras.png with the faceless crowd
o=$(realpath "$1"); shift; cd "$(dirname "$0")" || exit; w=${*:-elsie mother stranger eli gorman ward hattie pip gus crabb harrow pierce mabel joss rosie nora}
set -e; node shot.cjs "sheet.html?all=1" "$o/everyone.png" "sheet.html?extras=1" "$o/extras.png" $(for i in $w; do echo "sheet.html?who=$i $o/$i.png"; done)
