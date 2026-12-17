set -e
# Fade through the surrounding color between the moving geometry and presentation artwork.
for shot in Outro Floor_Selection; do
 if [ "$shot" = Outro ]; then shotframes=192;point=119; len=16; col=0x07182f; else shotframes=207;point=139;len=9;col=white;fi
 ffmpeg -loglevel error -y -i CampusFix_${shot}.mp4 -loop 1 -framerate 30 -i ${shot}_Final_Frame.png -filter_complex "[0:v]trim=end_frame=$point,fade=out:start_frame=$((point-len)):nb_frames=$len:color=$col,setpts=PTS-STARTPTS[v];[1:v]trim=end_frame=$((shotframes-point)),format=yuv420p,fade=in:start_frame=0:nb_frames=$((len+6)):color=$col,setpts=PTS-STARTPTS[end];[v][end]concat=n=2:v=1:a=0[out]" -map '[out]' -c:v libx264 -threads 2 -crf 15 -preset veryfast -pix_fmt yuv420p -movflags +faststart ../work/${shot}.mp4
 mv ../work/${shot}.mp4 CampusFix_${shot}.mp4
done
for name in Outro Floor_Selection; do
 ffmpeg -loglevel error -y -i CampusFix_${name}.mp4 -map 0:v -c copy -video_track_timescale 30 -bsf:v setts=pts=PTS:dts=DTS:duration=1 -movflags +faststart ../work/constant.mp4
 mv ../work/constant.mp4 CampusFix_${name}.mp4
done
