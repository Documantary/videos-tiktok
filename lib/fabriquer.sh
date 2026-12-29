#!/bin/bash
# usage : lib/fabriquer.sh ep02   -> videos/ep02.mp4, videos/ep02-planche.jpg, videos/ep02-controle.txt
set -euo pipefail
E="$1"; [[ "$E" =~ ^ep[0-9]{2,4}$ ]] || { echo "nom invalide"; exit 1; }
D="episodes/$E"; mkdir -p videos
IMAGES=$(python3 -c "import sys;sys.path[:0]=['lib','$D'];import images as m;print(int(round(getattr(m,'D',38)*30)))")
M=$((IMAGES/2))
python3 "$D/musique.py"
python3 "$D/voix.py" > voix.log 2>&1 || { tail -30 voix.log; exit 1; }
python3 "$D/images.py" r 0 $M p1.mp4 & A=$!
python3 "$D/images.py" r $M $IMAGES p2.mp4 & B=$!
wait $A; wait $B
printf "file p1.mp4\nfile p2.mp4\n" > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy muet.mp4
bash lib/mix2.sh voix.wav musique.wav muet.mp4 "videos/$E.mp4"
ffmpeg -v error -y -i "videos/$E.mp4" -vf "fps=1/2.4,scale=220:-1,tile=8x2" -frames:v 1 "videos/$E-planche.jpg"
{ grep '^>' voix.log; ffmpeg -hide_banner -i "videos/$E.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):|Duration|Stream"; } > "videos/$E-controle.txt"
cat "videos/$E-controle.txt"
