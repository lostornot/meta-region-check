# Meta Region Check

A lightweight, unauthenticated network diagnostic for two independent public Meta localization signals. No account, login, cookies or third-party API required. Requires Python 3 and curl.

```bash
python3 meta-region-check.py
python3 meta-region-check.py --method legal --family 4
python3 meta-region-check.py --json
```

- **Meta Legal**: reads `DollyLocalizationConfig.country` from `https://www.meta.com/legal/`.
- **Instagram**: reads `PolarisSiteData.country_code` from the public Instagram phone registration page.
- IPv4 and IPv6 are tested separately with curl; local proxy configuration is bypassed.
- A failed HTTP request, missing or ambiguous field, or unexpected redirect is reported as unknown. These fields are unofficial localization signals, not definitive proof of account region, product eligibility, or a shared Meta GeoIP database. The methods can disagree and may change.

Run on the actual egress machine; no infrastructure or private configuration is included.
