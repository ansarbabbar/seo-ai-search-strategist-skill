#!/usr/bin/env python3
"""Bounded same-host crawler. Use only on sites you own or are authorized to test."""
import argparse,csv,time,urllib.request,urllib.error
from html.parser import HTMLParser
from urllib.parse import urljoin,urlparse,urldefrag
from collections import deque
class Links(HTMLParser):
    def __init__(self): super().__init__(); self.hrefs=[]
    def handle_starttag(self,t,attrs):
        if t=="a":
            h=dict(attrs).get("href")
            if h: self.hrefs.append(h)
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("start_url"); p.add_argument("--max-urls",type=int,default=100); p.add_argument("--max-depth",type=int,default=3); p.add_argument("--delay",type=float,default=.7); p.add_argument("--timeout",type=float,default=12); p.add_argument("--user-agent",default="SEO-Audit-Crawler/2.0"); p.add_argument("-o","--output",default="crawl.csv"); a=p.parse_args()
    start=urlparse(a.start_url)
    if start.scheme not in ("http","https") or not start.netloc: p.error("start_url must be absolute http(s)")
    host=start.netloc.lower(); q=deque([(a.start_url,0)]); seen=set(); rows=[]
    while q and len(seen)<max(1,a.max_urls):
        url,depth=q.popleft(); url=urldefrag(url)[0]
        if url in seen: continue
        z=urlparse(url)
        if z.netloc.lower()!=host or z.scheme not in ("http","https"): continue
        seen.add(url); status=""; final=""; ctype=""; err=""; out=[]
        try:
            req=urllib.request.Request(url,headers={"User-Agent":a.user_agent})
            with urllib.request.urlopen(req,timeout=a.timeout) as r:
                status=r.status; final=r.geturl(); ctype=r.headers.get("Content-Type",""); body=r.read(2_000_000)
            if "text/html" in ctype.lower() and depth<a.max_depth:
                parser=Links(); parser.feed(body.decode("utf-8","replace"))
                for href in parser.hrefs:
                    target=urldefrag(urljoin(final,href))[0]; tz=urlparse(target)
                    if tz.netloc.lower()==host and tz.scheme in ("http","https") and target not in seen: out.append(target)
        except urllib.error.HTTPError as e: status=e.code; final=e.geturl(); err=str(e)
        except Exception as e: err=str(e)
        rows.append([url,depth,status,final,ctype,len(out),err])
        for target in out:
            if len(seen)+len(q)<a.max_urls: q.append((target,depth+1))
        time.sleep(max(0,a.delay))
    with open(a.output,"w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["url","depth","status","final_url","content_type","new_internal_links_found","error"]); w.writerows(rows)
    print(f"Crawled {len(rows)} URLs from {a.start_url} -> {a.output}")
if __name__=="__main__": main()
