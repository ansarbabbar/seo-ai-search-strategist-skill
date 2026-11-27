#!/usr/bin/env python3
"""Export URLs from a public XML sitemap or sitemap index to CSV."""
import argparse, csv, time, urllib.request, xml.etree.ElementTree as ET
from urllib.parse import urlparse
NS={"sm":"http://www.sitemaps.org/schemas/sitemap/0.9"}
def fetch(url, timeout, ua):
    req=urllib.request.Request(url,headers={"User-Agent":ua})
    with urllib.request.urlopen(req,timeout=timeout) as r: return r.read()
def collect(url, timeout, ua, delay, seen):
    if url in seen: return []
    seen.add(url); root=ET.fromstring(fetch(url,timeout,ua)); kind=root.tag.rsplit("}",1)[-1]
    if kind=="sitemapindex":
        out=[]
        for n in root.findall("sm:sitemap/sm:loc",NS):
            child=(n.text or "").strip()
            if child: time.sleep(delay); out.extend(collect(child,timeout,ua,delay,seen))
        return out
    if kind=="urlset": return [(n.text or "").strip() for n in root.findall("sm:url/sm:loc",NS) if (n.text or "").strip()]
    raise ValueError("Unsupported sitemap XML root: "+kind)
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("sitemap_url"); p.add_argument("-o","--output",default="sitemap-urls.csv"); p.add_argument("--timeout",type=float,default=15); p.add_argument("--delay",type=float,default=.3); p.add_argument("--user-agent",default="SEO-Audit-SitemapInventory/2.0"); a=p.parse_args()
    u=urlparse(a.sitemap_url)
    if u.scheme not in ("http","https") or not u.netloc: p.error("Provide an absolute http(s) sitemap URL")
    urls=collect(a.sitemap_url,a.timeout,a.user_agent,max(0,a.delay),set())
    with open(a.output,"w",newline="",encoding="utf-8") as f: w=csv.writer(f); w.writerow(["url"]); w.writerows([[x] for x in urls])
    print(f"Exported {len(urls)} URLs to {a.output}")
if __name__=="__main__": main()
