# -*- coding: utf-8 -*-
"""Merge images/CREDITS_<route>.md into images/CREDITS.md and report photos on disk vs photos referenced by routes."""
import os, glob, sys, re, importlib
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE); sys.path.insert(0,HERE)
parts=sorted(glob.glob(os.path.join(ROOT,"images","CREDITS_*.md")))
out=["# Photograph credits · Time Warp IX: Civil Rights","","Every image is public domain or no-known-restrictions (Library of Congress, NARA, DoD, NASA, presidential libraries, Wikimedia Commons PD; a few Creative Commons files are marked with their attribution). Per-route logs follow; the shared crossing photos are first.",""]
for p in parts:
    out.append(open(p,encoding="utf-8").read().strip()); out.append("")
open(os.path.join(ROOT,"images","CREDITS.md"),"w",encoding="utf-8").write("\n".join(out))
used=set()
for r in ["green","lewis","wallace","jackson","switzer"]:
    try: m=importlib.import_module(f"routes.{r}")
    except Exception as e: print("  (no route yet)",r); continue
    used.add(m.ROUTE["portrait"])
    for s in m.SLIDES:
        if s.get("photo"): used.add(s["photo"])
disk={os.path.basename(f) for f in glob.glob(os.path.join(ROOT,"images","*.jpg"))}
print("credits merged from",len(parts),"files;",len(disk),"jpgs on disk;",len(used),"referenced;")
print("  referenced but missing:",sorted(used-disk))
print("  on disk, unreferenced:",sorted(disk-used))
