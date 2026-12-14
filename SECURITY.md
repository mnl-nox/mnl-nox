# Security Policy

## Supported scope

This repository contains the public, static portfolio published through GitHub Pages. Security reports are welcome for vulnerabilities that affect this website, its repository configuration, or its deployment workflow.

## Reporting a vulnerability

Do not publish exploitable details in a public issue.

Please send a private report to **ghostnether82@gmail.com** with:
- A concise description and affected URL, file, or workflow.
- Reproduction steps and potential impact.
- A proof of concept that avoids accessing, modifying, or exposing other people's data.
- Any suggested mitigation, if available.

Please allow a reasonable period for triage and remediation before public disclosure. Do not perform denial-of-service tests, social engineering, or tests against third-party systems.

## Security controls and limitations

The site applies a restrictive Content Security Policy through an HTML meta element, a strict referrer policy, HTTPS-only external links, and automated repository checks.

GitHub Pages does not provide this repository with arbitrary control over all HTTP response headers. In particular, headers such as `Strict-Transport-Security`, `X-Content-Type-Options`, `X-Frame-Options`, and a response-header `Permissions-Policy` must be configured at a hosting layer that supports them. The CSP meta policy cannot enforce `frame-ancestors`; do not treat it as a replacement for response headers.

This is a static portfolio, not an authenticated application. Do not submit secrets, credentials, or sensitive personal data through its contact links.
