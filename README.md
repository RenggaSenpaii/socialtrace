# SOCIALTRACE

```text
███████╗ ██████╗  ██████╗██╗ █████╗ ██╗     ████████╗██████╗  █████╗  ██████╗███████╗
██╔════╝██╔═══██╗██╔════╝██║██╔══██╗██║     ╚══██╔══╝██╔══██╗██╔══██╗██╔════╝██╔════╝
███████╗██║   ██║██║     ██║███████║██║        ██║   ██████╔╝███████║██║     █████╗
╚════██║██║   ██║██║     ██║██╔══██║██║        ██║   ██╔══██╗██╔══██║██║     ██╔══╝
███████║╚██████╔╝╚██████╗██║██║  ██║███████╗   ██║   ██║  ██║██║  ██║╚██████╗███████╗
╚══════╝ ╚═════╝  ╚═════╝╚═╝╚═╝  ╚═╝╚══════╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚══════╝
```

OSINT Username Enumeration & Social Media Discovery Toolkit

---

SocialTrace is a Python-based OSINT toolkit designed to discover usernames across multiple platforms and generate investigation-style reports.

The toolkit performs username enumeration against various public platforms and generates terminal and HTML-based OSINT reports.

---

# Features

- Username Enumeration
- Multi-Platform Discovery
- OSINT HTML Reporting
- Rich Terminal Interface
- Public Profile Discovery
- DFIR & OSINT Learning Project

---

# Supported Platforms

- GitHub
- GitLab
- Reddit
- Instagram
- Facebook
- Twitter/X
- Threads
- TikTok
- Telegram
- Spotify
- Steam
- Twitch
- YouTube
- Medium
- Pinterest
- Discord
- TryHackMe
- HackTheBox
- HackerOne
- Bugcrowd
- DockerHub
- Kaggle
- Replit
- Roblox
- And many more

---

# Project Structure

```bash
socialtrace/
│
├── cli.py
├── checker.py
├── sites.py
├── requirements.txt
├── setup.py
│
├── reports/
│   └── html_report.py
│
└── samples/
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/socialtrace.git
```

```bash
cd socialtrace
```

---

## Create Virtual Environment

```bash
python3 -m venv venv
```

---

## Activate Virtual Environment

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Requirements

```txt
requests
rich
typer
```

---

# Usage

# Username Enumeration

```bash
python cli.py username
```

Example:

```bash
python cli.py renggasenpaii
```

---

# Generate HTML Report

```bash
python cli.py renggasenpaii -o report.html
```

---

# Open Report

```bash
firefox report.html
```

---

# Example Output

```text
FOUND GitHub
FOUND Reddit
FOUND Instagram
NOT FOUND TikTok
```

---

# HTML Reporting

SocialTrace supports OSINT-style HTML reporting including:

- Platform Discovery
- Profile Status
- Profile URLs
- Investigation-Friendly Layout

---

# Legal Disclaimer

This project is intended for:

- OSINT Learning
- DFIR Research
- Security Research
- Educational Purposes
- Authorized Investigations

The author is not responsible for misuse.

---

# Author

Built for OSINT & DFIR Research.