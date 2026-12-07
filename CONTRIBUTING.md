# Contributing to JanSetu AI

JanSetu AI welcomes focused contributions that make digital services easier to understand and access.

## Development

Fork the repository and create a branch for your changes. Install the development requirements and run the tests from the repository root:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

For frontend changes, test keyboard navigation, mobile layouts, large text, senior mode, high contrast, and all four interface languages. For backend changes, include regression tests covering invalid inputs, unavailable models and unsupported questions.

## Knowledge base and translations

Each new guide must include an official source URL, applicable jurisdiction, review date, answer text and relevant search terms. Verify that the source supports the instructions. Avoid copying third-party content in violation of its reuse conditions. Seek native-speaker review of Hindi, Malayalam and Tamil translations. Do not invent eligibility, deadlines, payment amounts or official contact details.

## Privacy and reporting

Use synthetic or redacted examples. Never submit personal documents, Aadhaar numbers, banking credentials, OTPs, access tokens or API keys in issues or pull requests. Report security problems privately as described in [SECURITY.md](SECURITY.md).

Please explain the change, its motivation, test results and remaining limitations in your pull request. Model integrations must not be described as validated until tested on real local inference.
