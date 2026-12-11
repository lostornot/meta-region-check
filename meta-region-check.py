#!/usr/bin/env python3
"""Compare public Meta Legal and Instagram country signals from the current network."""
import argparse
import json
import re
import subprocess
from urllib.parse import urlsplit

METHODS = {
    "legal": ("https://www.meta.com/legal/", "DollyLocalizationConfig", "country"),
    "instagram": ("https://www.instagram.com/accounts/signup/phone/", "PolarisSiteData", "country_code"),
}

def check(method, family, timeout):
    url, config, field = METHODS[method]
    command = ["curl", "-q", "--noproxy", "*", "-"+family, "-sS", "-L",
               "--max-redirs", "5", "--proto-redir", "=https", "--max-time", str(timeout),
               "-w", "\nMETA_HTTP:%{http_code} %{url_effective}", url]
    if method == "instagram":
        command[2:2] = ["-A", "Mozilla/5.0 Mobile"]
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout+3)
        body, sep, status = result.stdout.rpartition("\nMETA_HTTP:")
        code, _, final_url = status.partition(" ")
        if result.returncode or not sep or code != "200" or urlsplit(final_url).hostname != urlsplit(url).hostname:
            return {"status": "unknown", "http": code or None, "region": None}
        pattern = r'"'+re.escape(config)+r'"\s*,\s*\[\s*\]\s*,\s*\{\s*"'+re.escape(field)+r'"\s*:\s*"([A-Z]{2})"'
        countries = set(re.findall(pattern, body))
        return {"status": "ok", "http": 200, "region": countries.pop()} if len(countries)==1 else {"status": "unknown", "http": 200, "region": None}
    except (OSError, subprocess.TimeoutExpired, ValueError):
        return {"status": "unknown", "http": None, "region": None}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--method", choices=["legal","instagram","both"], default="both")
    parser.add_argument("--family", choices=["4","6","both"], default="both")
    parser.add_argument("--timeout", type=int, choices=range(3,61), default=15, metavar="SECONDS")
    parser.add_argument("--json", action="store_true")
    args=parser.parse_args()
    methods=METHODS if args.method=="both" else [args.method]
    families=["4","6"] if args.family=="both" else [args.family]
    results={m:{"IPv"+f:check(m,f,args.timeout) for f in families} for m in methods}
    if args.json: print(json.dumps(results, indent=2))
    else:
        for m, stacks in results.items():
            for f, r in stacks.items(): print(f"{m:10} {f:5} {r['region'] or 'unknown'}")
if __name__=="__main__": main()
