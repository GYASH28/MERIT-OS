# MeritOS by BrayroAI

Good work deserves the right credit.

MeritOS is an evidence-backed contribution attribution and employee protection platform. It tracks registered work and collaborative credits, not employee activity or personal communications.

## Release v0.4.0 — local development

The cumulative local release implements:
- Phase 01: tenant-scoped identities, sessions, project access, versioned policy and administrative audit.
- Phase 02: bounded native evidence registration, version history, SHA-256 fingerprints, Ed25519-signed local receipts, quarantine and self-claims.
- Phase 03: rebuildable claim projection, own contribution passport, evidence-linked graph and timeline, immutable credit revisions, submission and individual acknowledgement.
- Phase 04: confidential report intake against a submitted credit statement, scoped reviewer assignment, shared notice, response, human decision, independent appeal, and revision-request records.

**Validation:** 42 automated API/database tests passed, including 32 earlier tests. Live loopback HTTP smoke test and Python/JavaScript syntax checks passed. Browser navigation in the build environment was blocked by administrator policy; visual and browser interaction verification remain pending.

This repository is public. This document contains only non-sensitive project status. The cumulative executable source is delivered as a separate local release archive. Do not commit employee data, database files, signing keys, credentials or case contents.

## Important boundaries

- Local synthetic data only. No public deployment of the current backend.
- Recorded claims and acknowledgements are not findings of authorship or employee performance.
- Confidential is not anonymous: authorized reviewers can see the intake. Respondents get a separately written notice.
- Reviewer independence checks plus attestation do not independently verify actual reporting relationships.
- A review decision can request a corrected credit statement; no automatic verdict, disciplinary action or historical rewrite.
- Local signatures do not provide independently trusted time, production key custody or malware clearance.
- Production-grade retention/deletion, notifications, reviewer conflict escalation, SLA rules, comprehensive accessibility testing and security assessment are not completed.

## Next phases

5. Workplace integrations, provider identity mapping, least-privilege ingestion and reconciliation.
6. Similarity detection, explainable flags and measured accuracy with human review.
7. Production infrastructure, independent security assessment, privacy/legal validation and pilot release.

The codebase should remain cumulative. Do not replace prior phases with disconnected mockups.
