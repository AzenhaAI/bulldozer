set -e
: "${SMM_ROOT:?set SMM_ROOT to the SMM working folder}"
cd "$SMM_ROOT"/pgday
IN=papagaio_day_in_madeira_1920x1080_multitrack.mp4; CUT=261.8; CARD=9.5
ffmpeg -v error -y -i $IN -loop 1 -t $CARD -i card.png -filter_complex "[0:v]trim=0:$CUT,setpts=PTS-STARTPTS,fps=30,format=yuv420p[v0];[1:v]scale=1920:1080,fps=30,format=yuv420p,trim=0:$CARD,setpts=PTS-STARTPTS,fade=in:st=0:d=0.3[v1];[v0][v1]concat=n=2:v=1:a=0[v]" \
 -map "[v]" -map 0:1 -map 0:2 -map 0:3 -map 0:4 -c:v libx264 -preset medium -crf 20 -c:a copy -movflags +faststart papagaio_day_in_madeira_endcard_1920x1080.mp4
ffmpeg -v error -y -sseof -1 -i papagaio_day_in_madeira_endcard_1920x1080.mp4 -frames:v 1 end.png
ffprobe -v error -show_entries stream=index,codec_type,duration:stream_tags=language -show_entries format=duration,size -of compact papagaio_day_in_madeira_endcard_1920x1080.mp4
echo ENC_DONE
