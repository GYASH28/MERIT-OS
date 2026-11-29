# MeritOS v0.8.2 — Deployment and accessibility

Cumulative local synthetic-data release. Preserves approved interface and all earlier application workflows.

## Verified in this increment

- Chromium accessibility-tree/DOM review of 19 sampled screens and states: one unnamed search dialog identified and corrected; no unnamed sampled interactive controls, missing image alt attributes, sub-24-pixel sampled controls (rounded boxes), or page-level horizontal overflow after fixes. Includes two 320 CSS-pixel views. This is a scoped custom review, not full WCAG 2.2 AA conformance.
- Six keyboard checks passed, including skip-link focus, dialog semantics and initial focus, modal traversal, Escape restoration, keyboard route heading focus and mobile disclosure focus. Initial route focus defect corrected.
- All 90 previous automated tests, eight workspace browser checks and two loopback HTTP smoke tests passed.
- PostgreSQL schema regeneration matched the existing rehearsal DDL exactly. Added disposable PostgreSQL 16 CI job and SQL assertions for absent tenant context, tenant separation, cross-tenant insert denial, audit immutability and restricted global user-table access. YAML parsed; SQL has NOT been executed against a PostgreSQL server.
- Added remote HTTPS verification script checking synthetic health, anonymous denial, authorized exact artifact digest, security headers, rejected writes and inaccessible backend/database paths.

## Remaining blockers

Vercel denied protected preview project creation (HTTP 403). Render workspace is accessible; no cloud service created. This repository remains public; only non-sensitive documentation is published here. Use a dedicated private repository accessible to Render for the separately delivered protected synthetic staging bundle. No secrets, signing keys, employee records or proprietary application source committed.

Writable production infrastructure remains blocked on actual PostgreSQL runtime migration, trusted context bootstrap, project/case-level isolation, service-role privileges, durable storage, managed keys, identity, provider and model validation, security and legal checks.

Full accessibility validation remains blocked on comprehensive contrast, zoom/text spacing, assistive-technology, complete workflow and independent WCAG review. Network/DNS prevented axe-core installation in the local environment. No certification, production launch, or live URL claimed.

Sources: https://www.w3.org/TR/WCAG22/ and https://render.com/docs/free.

Executable cumulative release, protected preview deployment bundle, and detailed test evidence delivered separately.