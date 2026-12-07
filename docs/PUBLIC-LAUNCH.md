# Public launch checklist

The source code is available publicly through GitHub. This is distinct from running a publicly accessible application.

## Validate the local release

- Install Python and Tesseract, including the required language data.
- Run the automated tests and start the server on 127.0.0.1.
- Install and configure the optional local Ollama models using the README.
- Verify real multilingual responses, citations, document extraction, translation, voice and graceful fallback.
- Test with ordinary users and older adults on mobile devices, including assistive technology. Use synthetic documents only.

## Before hosting

- Choose a provider that supports Python and sufficient inference resources; confirm its current pricing, acceptable-use terms and model licenses.
- Keep Ollama private. Never put model API keys in public frontend code.
- Isolate untrusted document processing, enforce server-side body, file, time and concurrency limits and rate-limit endpoints.
- Review dependencies, prompt injection, multilingual accuracy and emergency fallback. Use HTTPS and a privacy notice.
- Configure source-review ownership and update schedules. Do not claim government affiliation.

GitHub Pages can host static documentation but cannot execute the FastAPI or Ollama backend. A Pages-only site is not the complete AI assistant.

## Release

Create a GitHub pre-release tagged `v1.0.0` on the tested main commit; title it **JanSetu AI v1.0.0 — Local Release Candidate**. Use the changelog and disclose unvalidated features. Do not advertise a public live application until a hosted instance has been independently tested.
