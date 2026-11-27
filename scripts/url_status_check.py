#!/usr/bin/env python3
"""Check HTTP status and redirect destination for URLs in a text file."""
import argparse,csv,time,urllib.request,urllib.error
from urllib.parse import urlparse
class Redirects(urllib.request.HTTPRedirectHandler):
    def __init__(self): self.count=0; super().__init__()
    def redirect_request(self,req,fp,code,msg,headers,newurl): self.count+=1; return super().redirect_request(req,fp,code,msg,headers,newurl)
def check(url,timeout,ua):
    h=Redirects(); op=urllib.request.build_opener(h); req=urllib.request.Request(url,headers={"User-Agent":ua})
    try:
        with op.open(req,timeout=timeout) as r: return r.status,r.geturl(),r.headers.get("Content-Type",""),h.count,""
    except urllib.error.HTTPError as e: return e.code,e.geturl(),e.headers.get("Content-Type",""),h.count,str(e)
    except Exception as e: return "","","",h.count,str(e)
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("input"); p.add_argument("-o","--output",default="url-status-report.csv"); p.add_argument("--timeout",type=float,default=15); p.add_argument("--delay",type=float,default=.5); p.add_argument("--user-agent",default="SEO-Audit-Status/2.0"); a=p.parse_args()
    urls=[x.strip() for x in open(a.input,encoding="utf-8") if x.strip() and not x.lstrip().startswith("#")]; rows=[]
    for i,u in enumerate(urls):
        z=urlparse(u); rows.append([u,*check(u,a.timeout,a.user_agent)] if z.scheme in ("http","https") and z.netloc else [u,"","","","","Invalid absolute URL"])
        if i<len(urls)-1: time.sleep(max(0,a.delay))
    with open(a.output,"w",newline="",encoding="utf-8") as f: w=csv.writer(f); w.writerow(["requested_url","status","final_url","content_type","redirect_count","error"]); w.writerows(rows)
    print(f"Checked {len(rows)} URLs -> {a.output}")
if __name__=="__main__": main()
