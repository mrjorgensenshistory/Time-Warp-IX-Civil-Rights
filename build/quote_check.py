# -*- coding: utf-8 -*-
"""Trace every <q>/<em> span in a route back to its research memo. usage: python build/quote_check.py <route> <memo.md>"""
import sys, re, importlib, os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
r, memo = sys.argv[1], sys.argv[2]
m=importlib.import_module(f"routes.{r}")
M=re.sub(r"[^a-z ]","",open(memo,encoding="utf-8").read().lower().replace("’","'"))
M=re.sub(r"\s+"," ",M)
n=miss=0
for s in m.SLIDES:
    for l in s.get("lines",[])+[b["text"] for b in s.get("buttons",[])]:
        for q in re.findall(r"<q>(.*?)</q>|<em>(.*?)</em>",l):
            q=(q[0] or q[1]); n+=1
            w=re.sub(r"\s+"," ",re.sub(r"[^a-z ]","",q.lower().replace("’","'"))).split()
            probe=" ".join(w[:6]) if len(w)>=6 else " ".join(w)
            if probe not in M: miss+=1; print("  NOT IN MEMO", s["id"], "|", q[:100])
print(r, n, "quoted spans,", miss, "unmatched")
for s in m.SLIDES:
    if s["type"]=="decision": print(" ", s["id"], s.get("year"), "|", s["title"], "|", [(b["text"][:45], bool(b.get("good"))) for b in s["buttons"]])
e=[s for s in m.SLIDES if s["type"]=="end"][0]; print("  END:", e["lines"][0])
