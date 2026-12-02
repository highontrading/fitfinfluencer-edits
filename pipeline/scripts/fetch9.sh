#!/bin/bash
# batch 9: Drive folder 1zRdwXMfNBPRjg5iHxLP20DFMbAFCAoBh, in recording order -> v53..v59
S=/tmp/claude-0/-home-user-fitfinfluencer-edits/2a167408-7f47-59d7-83a9-be8322dc90b6/scratchpad; cd $S
mkdir -p raw9; n=52
for id in 1I9KQFBa8KayWmsPvi9Rw_VKK7iioTYwF 1eP-csI4fsJYOUVhZK6aayVrrDHmxlDfJ 17sd77WMww8umsVhk5-2ZidT4pqRRLtCc 13AJrjwhZiCLK1_vP3IwTa85eb9DjC_0j 1PpBMIPsCS_h5DIczmbLovRluTuatB32m 1XTtDJVFe-rwI_uffQPZ4qb7-tB-ZfUP- 1DEL0X1ME5Ra2NAiSa_bsqvhK1BrIkti8; do
  n=$((n+1))
  for k in 1 2 3; do python3 -I -c "import gdown,sys; gdown.download(id=sys.argv[1], output=sys.argv[2], quiet=True)" $id raw9/r$n.mp4 && [ -s raw9/r$n.mp4 ] && break; sleep 10; done
  ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt -show_entries format=duration,size -of compact raw9/r$n.mp4 > work/probe$n.txt
  mv raw9/r$n.mp4 work/v$n.mp4
  ffmpeg -v error -y -i work/v$n.mp4 -map 0:a:0 -ac 1 -ar 16000 -c:a pcm_s16le work/a$n.wav < /dev/null
  echo "v$n done $(head -1 work/probe$n.txt) $(grep format work/probe$n.txt)" >> work/fetch9.log
done
echo ALLDONE >> work/fetch9.log
