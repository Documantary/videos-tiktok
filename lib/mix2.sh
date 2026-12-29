#!/bin/bash
# usage: mix2.sh voix.wav musique.wav video_muette.mp4 sortie.mp4  -> voix devant, musique baissee, -14 LUFS
F="[0]highpass=f=70,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=12:release=160:makeup=1.8,aformat=channel_layouts=stereo,asplit[v][k];[1]volume=-8dB,equalizer=f=1800:t=q:w=1:g=-3[m];[m][k]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=500[d];[v][d]amix=2:normalize=0"
I=$(ffmpeg -hide_banner -i "$1" -i "$2" -filter_complex "$F,ebur128[o]" -map "[o]" -f null - 2>&1 | grep -E "^ +I:" | tail -1 | awk '{print $2}')
G=$(python3 -c "print(-14-($I))")
ffmpeg -v error -y -i "$1" -i "$2" -i "$3" -filter_complex "$F,volume=${G}dB,alimiter=limit=0.84:level=false,aresample=44100[o]" -map 2:v -map "[o]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "$4"
