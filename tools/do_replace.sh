#!/bin/bash
# 按 fixA/fixB 的 fix.tsv 逐页 source replace（可续跑：跳过 /home/user/done.list 里已有的）
cd /home/user/988g14m9dw-song-shu-wen-yuan-ge
for d in fixA fixB; do
  tail -n +2 /home/user/$d/fix.tsv | while IFS=$'\t' read vol pg pair seq page oldc newc; do
    [ "$vol/$seq" = "01/0021a" ] && continue
    grep -qx "$vol/$seq" /home/user/done.list && continue
    /home/user/tools/gj.sh source replace 988g14m9dw $vol $seq /home/user/$d/$vol/$seq.png --why "宋书拆页修正：djvu页$pg $pair 开版框边被裁短，按中缝粗线重算 crop" -w . 2>&1 | tail -1 | sed "s|^|$vol $seq |" | tee -a /home/user/do_replace.log
  done
done
echo ALLDONE | tee -a /home/user/do_replace.log
