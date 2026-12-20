set -e
: "${SMM_ROOT:?set SMM_ROOT to the SMM working folder}"
cd "$SMM_ROOT"/pgday
R="repos/AzenhaAI/madeira-ativa/contents/youtube/app_videos/papagaio"
for f in papagaio_day_in_madeira_1920x1080_multitrack.mp4 papagaio_day_in_madeira_1920x1080.en.srt papagaio_day_in_madeira_1920x1080.pt.srt papagaio_day_in_madeira_1920x1080.de.srt papagaio_day_in_madeira_1920x1080.ru.srt thumb_papagaio_1280x720.jpg; do
  [ -s "$f" ] || gh api "$R/$f?ref=youtube-cultural-map-video" -H "Accept: application/vnd.github.raw" > "$f"
done
ffprobe -v error -show_entries stream=index,codec_type,codec_name:stream_tags=language,title -show_entries format=duration -of compact multitrack.mp4 2>/dev/null || true
ffprobe -v error -show_entries stream=index,codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels:stream_tags=language,title -show_entries format=duration -of compact papagaio_day_in_madeira_1920x1080_multitrack.mp4
echo DL_DONE
