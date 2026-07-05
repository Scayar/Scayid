<div align="center">

# 🕵️‍♂️ Scayid v2

> **Next-generation identity generator with coherence engine**

![Python](https://img.shields.io/badge/python-3.10%2B-blue?style=flat-square&logo=python&logoColor=white)
![License](https://img.shields.io/badge/license-GPL%203.0-green?style=flat-square)
![Version](https://img.shields.io/badge/version-2.0.0-brightgreen?style=flat-square)
![Tests](https://img.shields.io/badge/tests-passing-success?style=flat-square)

**Generate realistic synthetic identities locally, export vCards, QR codes, and beautiful HTML profiles.**

[Features](#-features) • [Installation](#-installation) • [Usage](#️-usage) • [Architecture](#-architecture) • [API](#-python-api)

</div>

---

## 🚀 What's New in v2

- **Local-first generation** with Faker (no internet required by default)
- **Coherence engine** links profession, salary, company size, and interests
- **Identity scoring** with completeness, coherence, realism, and threat level
- **Seeded generation** for reproducible identities (`--seed 42`)
- **Batch mode** for generating many identities at once
- **Clean architecture** with services, providers, exporters, and validators
- **Full test suite** with CI on Python 3.10, 3.11, and 3.12
- **Typer CLI** with `doctor`, `batch`, themes, and offline mode

---

## 🎬 Demo

<p align="center">
  <img src="./docs/demo.gif" alt="Scayid Demo" width="700">
</p>

---

## ✨ Features

### Core
- Ultra-modern CLI with Rich output
- Comprehensive identity data (personal, employment, financial, security, digital)
- Profile pictures via DiceBear API (`-p`)
- Gender, nationality, and profession filtering
- Deterministic seeded generation

### Export Formats
- **HTML** (hacker, minimal, corporate themes)
- **vCard (VCF)** for contact import
- **QR Code** for mobile scanning
- **JSON / CSV / TXT** for automation

### Intelligence
- Profession-aware salary and industry matching
- Luhn-valid credit card numbers
- Digital footprint coherence (OS, user agent, IP)
- Identity quality scoring

---

## 📦 Installation

```bash
git clone https://github.com/Scayar/scayid.git
cd scayid
pip install -e ".[dev]"
```

---

## 🛠️ Usage

### Generate an Identity

```bash
scayid generate -g
python -m scayid generate -g
```

### With Options

```bash
# With profile picture
scayid generate -p --gender male -n US -r "Cybersecurity Engineer"

# JSON export with seed
scayid generate -g -f json --seed 42 -o ./output

# Offline mode (no avatar download)
scayid generate -g --offline

# HTML theme
scayid generate -g --theme corporate

# Legacy web scraper source
scayid generate -g --source web
```

### Batch Generation

```bash
scayid batch --count 10 -f json -o ./identities/
scayid batch -c 5 --gender female -n UK --seed 100
```

### Utility Commands

```bash
scayid doctor      # Check environment health
scayid version     # Show version
scayid about       # Author info
scayid banner      # Show ASCII banner
scayid -x          # Hack mode animation
```

### Command Reference

| Command | Description |
|---------|-------------|
| `generate -g` | Generate a new identity |
| `generate -p` | Include profile picture |
| `-r, --role` | Set profession |
| `-n, --nationality` | Set country code (US, UK, SA, etc.) |
| `--gender` | male or female |
| `-f, --format` | txt, json, csv, html |
| `-o, --output` | Output directory |
| `--seed` | Deterministic seed |
| `--source` | faker (default) or web |
| `--theme` | hacker, minimal, corporate |
| `--offline` | Skip network requests |
| `batch -c N` | Generate N identities |

---

## 🏗️ Architecture

```
scayid/
├── cli/              # Typer CLI and UI
├── core/
│   ├── models/       # Pydantic identity models
│   ├── generators/   # Financial, digital, personality
│   ├── providers/    # Faker (default) + Web scraper
│   ├── validators/   # Gender, nationality
│   └── intelligence/ # Coherence + scoring engines
├── export/           # HTML, vCard, QR, JSON, CSV, TXT
├── services/         # IdentityService orchestrator
├── config/           # Settings and locale rules
└── utils/            # Luhn, paths, logging
```

```mermaid
flowchart LR
    CLI[Typer CLI] --> Service[IdentityService]
    API[Python API] --> Service
    Service --> Provider[Faker / Web]
    Service --> Coherence[Coherence Engine]
    Service --> Scoring[Scoring Engine]
    Service --> Export[Export Pipeline]
    Export --> Files[HTML / VCF / QR / JSON]
```

---

## 🐍 Python API

```python
from scayid import IdentityService, ExportConfig

service = IdentityService()

identity = service.generate(
    gender="male",
    nationality="US",
    profession="Software Developer",
    seed=42,
)

result = service.export(identity, ExportConfig(
    formats=["html", "json", "vcf", "qr"],
    output_dir="./output",
    include_avatar=True,
    theme="hacker",
))

print(result.identity.name)
print(result.files)
```

---

## 🧪 Development

```bash
pip install -e ".[dev]"
pytest --cov=scayid
ruff check .
python -m scayid doctor
```

---

## 🛡️ Disclaimer

Scayid is for **educational, research, and authorized red teaming only**.

- ✅ Demos, testing, security research, privacy education
- ❌ Fraud, impersonation, harassment, or illegal activity

---

## 📞 Credits

**Author:** [Scayar](https://scayar.com)

[![Telegram](https://img.shields.io/badge/Telegram-@im_scayar-39ff14?style=flat-square&logo=telegram)](https://t.me/im_scayar)

---

<div align="center">

**Made with care by Scayar** | *Stay stealthy, operator.* 🕵️‍♂️

</div>
