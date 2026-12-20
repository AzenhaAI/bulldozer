set -e
: "${SMM_ROOT:?set SMM_ROOT to the SMM working folder}"
cd "$SMM_ROOT"/pgday
IN=papagaio_day_in_madeira_1920x1080_multitrack.mp4; CUT=261.8; CARD=9
FC="[0:v]trim=0:$CUT,setpts=PTS-STARTPTS,fps=30,format=yuv420p[v0];[1:v]scale=1920:1080,fps=30,format=yuv420p,trim=0:$CARD,setpts=PTS-STARTPTS,fade=in:st=0:d=0.3[v1];[v0][v1]concat=n=2:v=1:a=0[v]"
for i in 1 2 3 4; do FC="$FC;[0:$i]atrim=0:$CUT,asetpts=PTS-STARTPTS,afade=out:st=$(echo "$CUT-1.2"|bc):d=1.2,apad=whole_dur=$(echo "$CUT+$CARD"|bc)[a$i]"; done
ffmpeg -v error -y -i $IN -loop 1 -t $CARD -i card.png -filter_complex "$FC" \
 -map "[v]" -map "[a1]" -map "[a2]" -map "[a3]" -map "[a4]" \
 -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 160k \
 -metadata:s:a:0 language=eng -metadata:s:a:0 title=English \
 -metadata:s:a:1 language=por -metadata:s:a:1 title="Português (Portugal)" \
 -metadata:s:a:2 language=deu -metadata:s:a:2 title=Deutsch \
 -metadata:s:a:3 language=rus -metadata:s:a:3 title="Русский" \
 -movflags +faststart papagaio_day_in_madeira_endcard_1920x1080.mp4
ffmpeg -v error -y -sseof -1 -i papagaio_day_in_madeira_endcard_1920x1080.mp4 -frames:v 1 end.png
ffprobe -v error -show_entries format=duration,size -of compact papagaio_day_in_madeira_endcard_1920x1080.mp4
echo ENC_DONE
