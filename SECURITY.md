# Security and privacy

## Supported status

JanSetu AI v1.0.0 is an experimental local release candidate, intended to run on loopback (127.0.0.1). It is not production-ready or an official public-service portal.

Do not expose the Ollama API or this local application to the public internet without additional hardening. Do not upload sensitive documents, secrets or credentials. OCR and generated explanations can contain errors; verify against original documents and official sources.

## Reporting a vulnerability

Use private vulnerability reporting on GitHub if available. Otherwise open a minimal issue asking the maintainer for a private reporting channel without publishing exploit details or personal data. Include the affected version, reproduction conditions, impact and a redacted test example in the private report.

## Public deployment requirements

Before enabling unrestricted public usage, review file-processing isolation and dependency security; enforce streaming request limits, rate limits and concurrency/time limits; add HTTPS, a suitable privacy notice and monitoring that avoids logging sensitive content. Test model prompt-injection resistance, accessibility and translation quality. Never expose model credentials in the browser.

For an emergency, contact the relevant official emergency service directly. JanSetu AI is not an emergency dispatch, medical diagnosis, financial transaction or government application system.
