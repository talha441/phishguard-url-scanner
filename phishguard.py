#!/usr/bin/env python3
"""PhishGuard — heuristic phishing URL risk scanner (offline)."""
import argparse,json,re,sys
from urllib.parse import urlparse,unquote
BRANDS=["facebook","google","bkash","nagad","rocket","paypal","microsoft","apple","amazon","whatsapp","instagram","bank"]
SHORTENERS={"bit.ly","tinyurl.com","t.co","goo.gl","rb.gy","cutt.ly","shorturl.at"}
WORDS=["login","verify","otp","pin","password","free","prize","winner","urgent","suspended","update-account","secure-check","claim"]
def scan(url):
    raw=url.strip(); u=raw if "://" in raw else "https://"+raw; p=urlparse(u); host=(p.hostname or "").lower(); full=unquote(raw.lower()); score=0; reasons=[]
    def add(n,r):
        nonlocal score; score+=n; reasons.append(r)
    if p.scheme!="https": add(15,"Not using HTTPS")
    if re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}",host): add(30,"Host is a raw IP address")
    if host in SHORTENERS: add(20,"URL shortener hides the real destination")
    if "xn--" in host: add(25,"Punycode domain can imitate a real brand")
    if "@" in raw.split("://",1)[-1].split("/",1)[0]: add(25,"@ sign can disguise the real host")
    if host.count(".")>=4: add(12,"Many subdomains")
    if host.count("-")>=3: add(10,"Many hyphens in domain")
    if len(raw)>90: add(8,"Unusually long URL")
    if "%" in raw: add(6,"Encoded characters in URL")
    for b in BRANDS:
        if b in full and not (host==b+".com" or host.endswith("."+b+".com")):
            add(22,f"Mentions '{b}' but is not the official {b}.com domain"); break
    hits=[w for w in WORDS if w in full]
    if hits: add(min(24,8*len(hits)),"Suspicious words: "+", ".join(hits[:5]))
    if re.search(r"\.(exe|apk|scr|bat|zip)(\?|$)",full): add(20,"Direct download of a risky file type")
    score=min(100,score); level="High risk" if score>=60 else "Suspicious" if score>=30 else "Lower risk"
    return {"url":raw,"host":host,"score":score,"level":level,"reasons":reasons or ["No common phishing signals found. Still verify the sender and domain."]}
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("url"); ap.add_argument("--json",action="store_true"); a=ap.parse_args(); r=scan(a.url)
    if a.json: print(json.dumps(r,indent=2))
    else:
        print(f"Risk: {r['score']}/100 — {r['level']}\nHost: {r['host']}"); [print(" -",x) for x in r['reasons']]
    return 0
if __name__=="__main__": sys.exit(main())
