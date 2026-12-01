#!/usr/bin/env python3
"""Bounded local log retrieval. Raw logs remain untouched."""
import argparse, collections, pathlib, re
DIAG=re.compile(r"\b(error|fatal|failed|failure|exception|traceback|warning|timeout|panic)\b|undefined reference",re.I)
def summarize(path,limit=24):
    tail=collections.deque(maxlen=4); diag={}; omitted=total=0
    with path.open(encoding="utf-8",errors="replace") as f:
        for i,line in enumerate(f,1):
            total=i; line=line.rstrip("\r\n"); tail.append((i,line))
            if DIAG.search(line):
                if line in diag: diag[line][1]+=1
                elif len(diag)<limit-4: diag[line]=[i,1]
                else: omitted+=1
    rows=dict(tail)
    for line,(i,n) in diag.items(): rows[i]=line+(f" [repeated {n}x]" if n>1 else "")
    return "\n".join([f"L{i}: {v[:240]}"+(" [clipped]" if len(v)>240 else "") for i,v in sorted(rows.items())]+[f"[{total} raw lines; {omitted} additional diagnostic occurrences omitted; consult raw log and exit status]"])
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("path",type=pathlib.Path); p.add_argument("--limit",type=int,default=24); a=p.parse_args()
    if not 4<=a.limit<=100: p.error("limit must be 4..100")
    print(summarize(a.path,a.limit))
