# 🎣 PhishGuard URL Scanner

A lightweight Python tool that scores suspicious links before you click — built for everyday users, students and small businesses.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white) ![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

## ✨ What it checks
- IP-address hosts, URL shorteners and punycode domains
- Brand impersonation (bank, bKash, Facebook, Google and more)
- Suspicious words: login, verify, OTP, free, prize, urgent
- Excessive subdomains, hyphens, @ tricks and encoded characters
- Missing HTTPS and risky file extensions
- Risk score 0–100 with plain-language reasons in English

## 🚀 Usage
```bash
python phishguard.py "https://example.com/login"
python phishguard.py --json "http://192.168.1.1/verify-otp"
```

> Heuristic guidance only — never enter OTP, PIN or password from a link someone sent you. Open the official app/site yourself.

## 🧪 Tests
```bash
python -m unittest discover -s tests -v
```

Made by **Abu Talha — Cyber Solution BD**
