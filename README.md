# ULTRON AI Desktop Assistant

> A modular, voice-enabled desktop assistant with Gemini-powered conversation, desktop automation, browser workflows, local memory, and an optional web dashboard.

**Repository:** [Retired-Faliure/Ultron-AI](https://github.com/Retired-Faliure/Ultron-AI)

## Project status

This repository is an actively prepared engineering port of the supplied ULTRON source archive. The original application is preserved as a working baseline while security, setup, dependency management, tests, and architecture are improved incrementally.

- **Runtime verification:** not yet completed on Windows, macOS, or Linux.
- **Security status:** local-first defaults are being applied; remote dashboard and autonomous code execution remain opt-in and require additional review.
- **License:** no license has been declared. See [NOTICE.md](NOTICE.md). Do not assume the code is open-source licensed for unrestricted reuse.

## Features in the supplied codebase

- Gemini-based text and live assistant workflows
- Speech recognition and text-to-speech
- Desktop interaction and system controls
- Browser automation and web search
- File operations and document generation
- Local memory and reminders
- Optional FastAPI remote dashboard
- Wake-word listener

Feature availability depends on operating system, installed optional dependencies, API access, and hardware.

## Quick start

### 1. Requirements

- Python 3.10 or newer (Python 3.11 is a sensible compatibility target until the dependency matrix is tested)
- Git
- A Google Gemini API key for Gemini-powered features
- Windows 10/11 is the primary supplied setup target; other platforms need validation

### 2. Clone and create an isolated environment

```powershell
git clone https://github.com/Retired-Faliure/Ultron-AI.git
cd Ultron-AI
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

On macOS/Linux, activate with `source .venv/bin/activate`.

### 3. Configure credentials

Copy `config/api_keys.json.example` to `config/api_keys.json`, then add your own API key. Never commit the real configuration file.

```powershell
Copy-Item config/api_keys.json.example config/api_keys.json
```

Alternatively, use the application's own configuration flow if it is available in your build.

### 4. Launch

```powershell
python main.py
```

For the wake-word listener, run `python wake_service.py` separately. Microphone access and speech-recognition network behavior depend on the selected backend.

## Dashboard security

The dashboard is **localhost-only by default**. It must not be exposed to a LAN or the public internet without reviewing [SECURITY.md](SECURITY.md) and [docs/SECURITY_HARDENING.md](docs/SECURITY_HARDENING.md).

To request LAN binding, set `ULTRON_DASHBOARD_ALLOW_LAN=1` and configure a valid local TLS certificate using `python scripts/generate_dev_cert.py`. The generated self-signed certificate is for development only; it is not a trusted production certificate. No firewall rules are changed automatically.

## Roadmap

See [docs/ROADMAP.md](docs/ROADMAP.md) for the staged engineering plan and release gates.

## Developer workflow

```powershell
python -m compileall -q .
python -m unittest discover -s tests -v
```

A small regression suite currently checks generated-project path traversal. CI also compiles all Python sources. A clean compile is not proof that GUI, audio, browser, API, or hardware integrations work.

## Repository layout

- `actions/` — desktop, browser, file, developer, and system tools
- `config/` — safe example configuration; private config and certificates are local-only
- `core/` — LLM, speech, and tool declarations
- `dashboard/` — optional FastAPI dashboard and static assets
- `memory/` — local memory and preferences
- `scripts/` — local developer utilities
- `docs/` — architecture and security documentation
- `tests/` — automated tests

## Attribution and contributions

See [NOTICE.md](NOTICE.md) before redistributing or relicensing. Contributions should follow [CONTRIBUTING.md](CONTRIBUTING.md).
