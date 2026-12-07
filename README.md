# JanSetu AI

**v1.0.0 · Local release candidate**

[![Tests](https://github.com/rameenkvr/jansetu-ai/actions/workflows/test.yml/badge.svg)](https://github.com/rameenkvr/jansetu-ai/actions/workflows/test.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

[Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Public launch checklist](docs/PUBLIC-LAUNCH.md) · [Report an issue](https://github.com/rameenkvr/jansetu-ai/issues)

**Technology that brings everyone closer.** An independent, multilingual everyday-service assistant designed for ordinary users and older adults. Maintained by Rameen KV with AI-assisted development. Not affiliated with any government or service provider.

## Why JanSetu?

Language barriers and complicated online procedures can prevent people from independently accessing essential services. JanSetu combines a source-linked guide library, accessibility-first navigation, document text extraction and optional local AI to help users understand information in their preferred language. It is designed for everyday users, older adults and people with limited digital experience.

## Quick start (Windows)

Install Python 3.10+ (3.11/3.12 recommended), extract this archive and open the project root in PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/ in Chrome or Edge. Leave the terminal open; Ctrl+C stops the server. `start-windows.bat` automates this basic setup. Linux/macOS: replace `py` with `python3` and `.venv\Scripts\python.exe` with `.venv/bin/python`. Initial package installation requires internet access.

## Features

- English, Hindi, Malayalam and Tamil interface, searchable starter tutorials, senior mode, light/dark/high-contrast settings and local preference storage.
- Ten reviewed-source guide entries: Aadhaar, DigiLocker, scheme discovery, pension life certificates, cyber fraud, emergency help, Android text size, consumer complaints, utility providers and scholarships. Each includes source links and review dates. The separate starter library is not identical to the reviewed API corpus.
- Optional local generative AI: source-grounded drafts and optional semantic retrieval, alongside deterministic guide answers. No match is reported if retrieval finds no suitable entry. Emergency/fraud keyword matches bypass generation.
- Document tools: text-layer PDF extraction (up to 20 pages), image OCR (PNG/JPEG/WebP; up to 10 MB), editable text, literal currency/date candidates and optional AI explanation. OCR requires separate Tesseract installation. Scanned PDFs without text layers are not supported; convert a page to an image manually. Dates and amounts are candidates, not verified due dates or totals.
- Optional model-based text translation into the selected interface language. Browser speech input and read-aloud depend on device/browser/language support and may use third-party services.

## Enable local AI (optional)

Install Ollama from https://ollama.com/ and keep it running. Example model choices (download sizes and quality vary; verify model licenses and compatibility):

```powershell
ollama pull qwen2.5:3b
ollama pull bge-m3
$env:JANSETU_MODEL = 'qwen2.5:3b'
$env:JANSETU_EMBED_MODEL = 'bge-m3'
.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

These are example local model names, not validated multilingual production recommendations. A larger local model may improve language quality. No API key is required. The backend calls the loopback Ollama API (`/api/chat`, `/api/embed`); use downloaded local models, not cloud models. Refer to https://docs.ollama.com/api/chat and https://docs.ollama.com/api/embed. Configure models **before** launching the server. `/api/health` reports configuration, not proof that the model is available. Without a configured model, curated guides and literal document highlights still work. Translation and AI explanations require a model. Check the optional AI box before processing document text or translating it.

The semantic search uses a small in-memory cosine index over guide text with an experimental threshold; FAISS is unnecessary for ten entries. Keyword matches take priority. Model responses are optional, unverified drafts; citations are from retrieved guides, not proof that every generated sentence is correct. No live model evaluation has been performed in this environment.

## Enable OCR

Install Tesseract OCR for your operating system and add the executable to PATH. Install traineddata for `eng`, `hin`, `mal`, and `tam`. Check with `tesseract --list-langs`. See https://tesseract-ocr.github.io/tessdoc/Installation.html. Choose an image on Scan & Understand, confirm it is redacted, extract text, and check it against the original. PDF text extraction does not require Tesseract.

## Architecture and API

```text
Browser -> FastAPI -> curated keyword search / optional semantic retrieval
                   -> reviewed guides + optional local model draft
                   -> image OCR / PDF text extraction / literal highlights
                   -> optional local translation and explanation
```

| Endpoint | Purpose |
|---|---|
| GET /api/health | Backend configuration |
| POST /api/ask | Source-linked service guidance |
| POST /api/extract | Base64 image or PDF text extraction |
| POST /api/explain | Literal date/amount candidates and optional explanation |
| POST /api/translate | Optional local model translation |
| /docs | FastAPI interactive API documentation |

## Tests

```powershell
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.venv\Scripts\python.exe -m pytest -q
```

31 automated tests passed in the development environment (29 core tests plus two static-preview tests), including real English image OCR and PDF text extraction, multilingual guide retrieval, invalid file handling, literal highlights and mocked AI/embedding integrations. The OCR test is skipped when Tesseract is missing. JavaScript syntax is checked separately. Native-speaker review, model quality evaluation, full browser/device accessibility testing and production security assessment are outstanding.

## Privacy and safety

Run only on loopback for personal testing. Redact sensitive information before sending files or text to the server. The app does not intentionally persist document content or questions. Optional AI runs through your configured local Ollama instance; browser speech may use external processing. No automatic submissions, payments, account logins, eligibility determinations or medical diagnoses. The model can hallucinate, OCR can misread and translations can be inaccurate. Always use the linked official source and original document for important decisions. In an emergency use official emergency services directly rather than this assistant.

## Public guide preview (GitHub Pages)

A separate static preview can be generated with `python scripts/build_public_preview.py public-preview`. It retains the four-language UI, accessibility settings and ten source-linked guides with browser-local keyword search. It deliberately disables file upload, speech input and live AI/translation; read-aloud uses locally available voices only. It is not the full local application.

To publish the preview, select **Settings → Pages → Source: GitHub Actions**, then open **Actions → Publish public guide preview → Run workflow**. The repository's Pages URL will be shown after a successful deployment. The workflow is manual to avoid deploying without the maintainer's choice.

## Public deployment

The full backend is not deployed. GitHub Pages alone cannot run the Python backend. Before any public launch, add authentication or abuse controls where appropriate, request/resource limits, isolation for untrusted files, HTTPS, privacy policy, licensed model hosting, security and accessibility review, and a process for keeping source data current. Do not expose the Ollama port publicly. Do not commit private documents or credentials. 

## Project structure

- `frontend/index.html` — responsive interface and browser integrations
- `backend/main.py` — FastAPI and guide retrieval
- `backend/ai.py` — optional Ollama retrieval and generation
- `backend/documents.py` — local OCR, PDF and literal highlights
- `knowledge_base/services.json` — multilingual guide corpus
- `tests/` — automated tests
- `.github/workflows/test.yml` — CI configuration; see the workflow badge for current status

This is a local release candidate, not a certified or production-ready public service. Model integration is implemented but real inference and regional-language accuracy still require evaluation. Advanced reminders, family accounts, and offline guide downloads remain future work.
