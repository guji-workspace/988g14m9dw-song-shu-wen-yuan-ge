#!/usr/bin/env python3
"""页图首尾 220 行内有没有版框横粗线（行墨占比>0.5）。没有＝拆页把上/下边裁进了字行里。
用法：rule_presence.py <册,...> <out.tsv>"""
import sys, glob, re
import numpy as np
from PIL import Image
vols=sys.argv[1].split(','); out=sys.argv[2]
def has(a):
    f=a.mean(1); return bool((f>0.5).any())
rows=[]
for v in vols:
    for f in sorted(glob.glob(f'data_full/{v}/*.png'), key=lambda x:int(re.search(r'(\d+)\.png',x).group(1))):
        p=int(re.search(r'(\d+)\.png',f).group(1))
        a=np.asarray(Image.open(f).convert('L'))<128
        h,w=a.shape; x0,x1=int(w*0.12),int(w*0.88)
        rows.append((v,p,w,h,has(a[:220,x0:x1]),has(a[-220:,x0:x1])))
with open(out,'w') as fo:
    fo.write('vol\tpage\tw\th\ttop_rule\tbot_rule\n')
    for r in rows: fo.write('\t'.join(map(str,r))+'\n')
bad=[r for r in rows if not (r[4] and r[5])]
print(len(rows),'页；缺线',len(bad))
for r in bad[:80]: print(r)
