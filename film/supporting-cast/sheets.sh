#!/bin/bash
# sheets.sh OUT_DIR: every character sheet as PNG
cd "$(dirname "$0")" && node shot.cjs $(for w in nyx hattie crabb pip harrow gus; do echo "sheet.html?who=$w $1/$w.png"; done)
