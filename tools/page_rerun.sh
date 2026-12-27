#!/bin/bash
# 用法：page_rerun.sh <册> —— 对该册换图页按页重跑（--from border_detect，铺底=整册包标签）
v=$1; c=2; [ "$v" = 12 ] && c=3
pg=$(cat /home/user/fixA/fix.tsv /home/user/fixB/fix.tsv | awk -F'\t' -v v=$v '$1==v{print $5}' | sort -n | uniq | paste -sd,)
[ -z "$pg" ] && { echo "$v 无换图页"; exit 0; }
/home/user/tools/gj.sh job submit --kind rerun --book-id 988g14m9dw --ws-repo guji-workspace/988g14m9dw-song-shu-wen-yuan-ge --book $v --cv v0.12.48 --override "{\"corpus\":$c}" --from border_detect --pages $pg --base cv0.12.48-c$c-g-e3b0c4-song-recut$v-1227 --no-main "宋书拆页换图页按页重跑，不落册" --change song-recut${v}p-1227 --batch song-1227p --manager-min 0.8.191 2>&1 | tail -1 | sed "s/^/$v: /"
