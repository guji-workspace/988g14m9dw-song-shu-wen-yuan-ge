#!/usr/bin/env python3
"""宋书线：读已取下的册产物包（products/<册>/char_decide、row_segment），出放行/待审/切分缺陷数与列形异常页。
用法：python3 tools/vol_stats.py 01 [12 ...]   （先 guji products pack fetch <册>）
只读，不写库。
"""
import glob, json, os, sys, collections

def load(p):
    return json.load(open(p, encoding="utf-8"))

def stats(vol, root="products"):
    base = os.path.join(root, vol)
    tot = adm = rev = segdef = 0
    doubts = collections.Counter()
    col_off = []      # 页列数不是 8
    cell_off = []     # 列格数异常（非夹注列：格数不是 21 且不在 1..21 的合理范围）
    pages = 0
    for f in sorted(glob.glob(os.path.join(base, "char_decide", "p*.json"))):
        d = load(f)["char_decide"]
        pg = d["page"]
        pages += 1
        for c in d["columns"]:
            for ch in c["chars"]:
                tot += 1
                if ch["admit"]:
                    adm += 1
                else:
                    rev += 1
                if "seg_defect" in (ch.get("doubts") or []):
                    segdef += 1
                for x in ch.get("doubts") or []:
                    doubts[x.split("(")[0]] += 1
    for f in sorted(glob.glob(os.path.join(base, "row_segment", "p*.json"))):
        d = load(f)["cells"]
        cols = d["columns"]
        if len(cols) != 8:
            col_off.append((d["page"], len(cols)))
        for c in cols:
            n = len(c["cells"])
            if n and n not in (21,):
                cell_off.append((d["page"], c["col"], n))
    return dict(vol=vol, pages=pages, cells=tot, admit=adm, review=rev,
                admit_pct=round(100 * adm / max(tot, 1), 2), seg_defect=segdef,
                seg_defect_pct=round(100 * segdef / max(tot, 1), 3),
                col_not8=col_off, short_cols=len(cell_off), top_doubts=doubts.most_common(12)), cell_off

if __name__ == "__main__":
    for v in sys.argv[1:]:
        s, off = stats(v)
        print(json.dumps(s, ensure_ascii=False))
        hist = collections.Counter(n for _, _, n in off)
        print("列格数分布(≠21)：", sorted(hist.items()))
