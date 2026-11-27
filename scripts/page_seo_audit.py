#!/usr/bin/env python3
"""Fetch explicit URLs and extract basic on-page SEO signals from returned HTML."""
import argparse,csv,time,urllib.request,urllib.error
from html.parser import HTMLParser
from urllib.parse import urlparse
class Extract(HTMLParser):
    def __init__(self):
        super().__init__(); self.title=False; self.title_text=""; self.meta={}; self.canonical=""; self.robots=[]; self.h=[]; self.hbuf=[]; self.links=0; self.images=0; self.images_missing_alt=0; self.jsonld=0
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if t=="title": self.title=True
        if t=="meta":
            k=(a.get("name") or a.get("property") or "").lower()
            if k in ("description","robots","googlebot","og:title","og:description"): self.meta[k]=a.get("content","")
            if k in ("robots","googlebot"): self.robots.append(a.get("content",""))
        if t=="link" and "canonical" in (a.get("rel") or "").lower().split(): self.canonical=a.get("href","")
        if t in ("h1","h2","h3"): self.hbuf.append([t,[]])
        if t=="a" and a.get("href"): self.links+=1
        if t=="img":
            self.images+=1
            if "alt" not in a: self.images_missing_alt+=1
        if t=="script" and a.get("type","").lower()=="application/ld+json": self.jsonld+=1
    def handle_endtag(self,t):
        if t=="title": self.title=False
        if self.hbuf and t==self.hbuf[-1][0]:
            tag,parts=self.hbuf.pop(); self.h.append((tag," ".join(parts).strip()))
    def handle_data(self,d):
        if self.title: self.title_text+=d.strip()+" "
        if self.hbuf: self.hbuf[-1][1].append(d.strip())
def fetch(url,timeout,ua):
    req=urllib.request.Request(url,headers={"User-Agent":ua})
    with urllib.request.urlopen(req,timeout=timeout) as r: return r.status,r.geturl(),r.headers.get("Content-Type",""),r.read()
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("input",help="Text file: one URL per line"); p.add_argument("-o","--output",default="page-seo-audit.csv"); p.add_argument("--timeout",type=float,default=15); p.add_argument("--delay",type=float,default=.5); p.add_argument("--user-agent",default="SEO-Audit-Page/2.0"); a=p.parse_args()
    urls=[x.strip() for x in open(a.input,encoding="utf-8") if x.strip() and not x.lstrip().startswith("#")]; rows=[]
    for i,u in enumerate(urls):
        try:
            status,final,ctype,body=fetch(u,a.timeout,a.user_agent); ex=Extract(); ex.feed(body.decode("utf-8","replace"))
            h1=" | ".join(x[1] for x in ex.h if x[0]=="h1"); headings=" | ".join(f"{t}:{v}" for t,v in ex.h)
            rows.append([u,status,final,ctype,ex.title_text.strip(),ex.meta.get("description",""),ex.canonical," | ".join(ex.robots),h1,headings,ex.links,ex.images,ex.images_missing_alt,ex.jsonld,""])
        except Exception as e: rows.append([u,"","","","","","","","","",0,0,0,0,str(e)])
        if i<len(urls)-1: time.sleep(max(0,a.delay))
    with open(a.output,"w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["requested_url","status","final_url","content_type","title","meta_description","canonical","robots","h1","headings","crawlable_anchor_count","image_count","images_without_alt_attribute","jsonld_script_count","error"]); w.writerows(rows)
    print(f"Audited {len(rows)} URLs -> {a.output}")
if __name__=="__main__": main()
