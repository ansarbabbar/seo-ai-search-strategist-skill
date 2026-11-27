#!/usr/bin/env python3
"""Summarize a backlink CSV by referring domain; flags are review cues, not toxicity verdicts."""
import argparse,csv,re
from collections import Counter,defaultdict
from urllib.parse import urlparse
def domain(v):
    try: return (urlparse(v if "://" in v else "https://"+v).hostname or "").lower().removeprefix("www.")
    except Exception: return ""
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("input"); p.add_argument("--source-url-column",default="source_url"); p.add_argument("--target-url-column",default="target_url"); p.add_argument("--anchor-column",default="anchor"); p.add_argument("-o","--output",default="backlink-domain-summary.csv"); a=p.parse_args()
    rows=list(csv.DictReader(open(a.input,encoding="utf-8-sig",newline="")))
    if not rows: p.error("Input CSV is empty")
    for col in (a.source_url_column,a.target_url_column):
        if col not in rows[0]: p.error(f"Missing column: {col}")
    groups=defaultdict(list)
    for r in rows: groups[domain(r.get(a.source_url_column,""))].append(r)
    with open(a.output,"w",newline="",encoding="utf-8") as f:
        fields=["referring_domain","backlink_rows","unique_targets","anchor_count","follow_rows","nofollow_sponsored_ugc_rows","review_cues"]
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
        for d,items in sorted(groups.items(),key=lambda x:len(x[1]),reverse=True):
            anchors=Counter(x.get(a.anchor_column,"").strip().lower() for x in items if x.get(a.anchor_column,"").strip())
            attrs=" ".join(x.get("link_attribute","").lower() for x in items)
            cues=[]
            if len(items)>=50: cues.append("high_link_row_count_review_context")
            if len(anchors) and anchors.most_common(1)[0][1]/sum(anchors.values())>.7: cues.append("dominant_anchor_review_context")
            w.writerow({"referring_domain":d,"backlink_rows":len(items),"unique_targets":len(set(x.get(a.target_url_column,"") for x in items)),"anchor_count":len(anchors),"follow_rows":sum(1 for x in items if "nofollow" not in x.get("link_attribute","").lower() and "sponsored" not in x.get("link_attribute","").lower() and "ugc" not in x.get("link_attribute","").lower()),"nofollow_sponsored_ugc_rows":sum(1 for x in items if any(k in x.get("link_attribute","").lower() for k in ("nofollow","sponsored","ugc"))),"review_cues":";".join(cues)})
    print(f"Summarized {len(rows)} rows across {len(groups)} domains -> {a.output}. Cues are not a toxicity assessment.")
if __name__=="__main__": main()
