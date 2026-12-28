# 🎣 PhishGuard URL Scanner

A lightweight Python tool that scores suspicious links before you click — built for everyday users, students and small businesses.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Copyright](https://img.shields.io/badge/Copyright-All%20Rights%20Reserved-red?style=for-the-badge)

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


## 📘 Run Guide / চালানোর গাইডলাইন

### Requirements
- Python 3.10 or newer
- No extra packages to install (standard library only)

### Step 1 — Download
Click **Code → Download ZIP** on GitHub, then unzip the folder. Or clone:
```bash
git clone <this-repository-url>
cd <repository-folder>
```

### Step 2 — Run
Use the exact command in the **Usage** section above. On Windows use `python`, on Mac/Linux/Termux use `python3` if `python` does not work.

### Step 3 — Test (optional, proves it works)
```bash
python -m unittest discover -s tests -v
```
All tests should show **OK**.

### Troubleshooting
- **Python not found:** install Python from python.org and tick “Add Python to PATH”.
- **Permission error:** run from your own user folder, not a system folder.
- **Network tools:** check internet connection and that the website/API is online.
- **Safety:** only scan/test your own website, app, files or systems you have written permission to test.

### সাহায্য
সমস্যা হলে GitHub-এ Issue খুলুন: https://github.com/talha441

## © Copyright
Copyright © 2026 Abu Talha — Cyber Solution BD. **All Rights Reserved.** Copying, reusing, modifying, distributing or selling this code without written permission is prohibited.
