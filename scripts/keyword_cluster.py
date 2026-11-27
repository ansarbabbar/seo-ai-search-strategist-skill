#!/usr/bin/env python3
"""Lightweight token-overlap clustering for keyword CSVs; human SERP/intent review required."""
import argparse,csv,re
from collections import defaultdict
STOP=set("the a an and or for to of in on with by from is are how what why best near".split())
def tokens(s):
    return {x for x in re.findall(r"[a-z0-9]+",s.lower()) if x not in STOP and len(x)>1}
def sim(a,b):
    return len(a&b)/len(a|b) if a|b else 0
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("input",help="CSV with a keyword column"); p.add_argument("--keyword-column",default="keyword"); p.add_argument("--threshold",type=float,default=.55); p.add_argument("-o","--output",default="keyword-clusters.csv"); a=p.parse_args()
    rows=list(csv.DictReader(open(a.input,encoding="utf-8-sig",newline="")))
    if not rows or a.keyword_column not in rows[0]: p.error(f"CSV must contain column '{a.keyword_column}'")
    clusters=[]; out=[]
    for row in rows:
        kw=row.get(a.keyword_column,"").strip(); ts=tokens(kw)
        if not kw: continue
        best=None; score=0
        for i,c in enumerate(clusters):
            s=sim(ts,c["tokens"])
            if s>score: best=i; score=s
        if best is not None and score>=a.threshold:
            clusters[best]["items"].append(row); clusters[best]["tokens"]|=ts
        else: clusters.append({"tokens":set(ts),"items":[row]})
    for i,c in enumerate(clusters,1):
        label=c["items"][0].get(a.keyword_column,"")
        for row in c["items"]: out.append({**row,"cluster_id":i,"cluster_seed":label,"similarity_method":"token_jaccard_heuristic"})
    fields=list(rows[0].keys())+["cluster_id","cluster_seed","similarity_method"]
    with open(a.output,"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(out)
    print(f"Created {len(clusters)} heuristic clusters from {len(out)} keywords -> {a.output}. Manually validate intent and SERPs.")
if __name__=="__main__": main()
