#!/bin/bash
# sheets.sh OUT_DIR [who...]: character sheets as PNG, and everyone.png with the whole cast
cd "$(dirname "$0")" || exit; o=$1; shift; w=${*:-noah finn mira adrian celeste bruno soleil emil brigida desmond morwen ronya seph otto iris nyx hazel barnaby augusta lucien cole jet}
set -e; node shot.cjs "sheet.html?all=1" "$o/everyone.png" $(for i in $w; do echo "sheet.html?who=$i $o/$i.png"; done)
