#!/usr/bin/env python3
"""页图上下边缘贴墨扫描：正常拆页裁在版框外留 48px 边距，边缘应是纸白；上/下边最外 6 行墨占比高＝字被裁在图边。
用法：edge_ink.py <册,...> <out.tsv> [阈值=0.04]"""
import sys, glob, re, os
import numpy as np
from PIL import Image
vols=sys.argv[1].split(','); out=sys.argv[2]; thr=float(sys.argv[3]) if len(sys.argv)>3 else 0.04
rows=[]
for v in vols:
    for f in sorted(glob.glob(f'data_full/{v}/*.png'), key=lambda x:int(re.search(r'(\d+)\.png',x).group(1))):
        p=int(re.search(r'(\d+)\.png',f).group(1))
        a=np.asarray(Image.open(f).convert('L'))<128
        h,w=a.shape
        x0,x1=int(w*0.08),int(w*0.92)
        t=a[:6,x0:x1].mean(); b=a[-6:,x0:x1].mean()
        rows.append((v,p,w,h,round(float(t),4),round(float(b),4)))
with open(out,'w') as fo:
    fo.write('vol\tpage\tw\th\ttop_ink\tbot_ink\n')
    for r in rows: fo.write('\t'.join(map(str,r))+'\n')
bad=[r for r in rows if r[4]>thr or r[5]>thr]
print(len(rows),'页；贴边',len(bad))
for r in bad[:60]: print(r)
