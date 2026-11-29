# MeritOS v0.5.0 / Phase 05 — Workplace source foundation

Local synthetic-data release. Extends phases 01–04; live external connectors are NOT enabled.

## Implementation
- Additive SQLite migration 005: tenant-scoped source grants, explicit subject mappings, immutable deliveries/events/observations, transactional jobs and local delivery checkpoints.
- Project steward proposes a synthetic GitHub or Google Drive source; a separate identity administrator approves. A contributor requests their own source-specific subject mapping; administrator approval is required. No email matching or external account-ownership verification.
- Bounded batches, timezone-aware timestamps, stable event IDs, delivery digest, cross-delivery deduplication and atomic rejection of conflicting metadata. Simplified redacted provider-shaped adapters check source reference and reject unexpected fields. These are not actual production webhook schemas.
- Manual processing: pending -> complete or blocked -> dead after five failed mapping attempts; explicit dead-job replay. Current project membership and active mapping required. Source disconnect stops new ingestion and hides current observations; mapping revocation also hides observations.
- Provider observations remain separate from signed native claims, credit statements and case evidence. No automatic authorship findings or employee scores.
- UI: Integrations registry, source status, counters, identity approval, sample delivery, processing and replay controls, project observations, personal passport observations; preserves editorial palette and previous workflows.

## API
GET /api/integrations
POST /api/projects/{p}/integrations
POST /api/integrations/{s}/approve, /disconnect
GET and POST /api/integrations/{s}/identities
POST /api/integrations/{s}/identities/approve, /identities/revoke
POST /api/integrations/{s}/deliveries, /provider-fixture, /process, /replay
GET /api/projects/{p}/source-observations
GET /api/integrations/my-observations

## Validation
53 automated tests passed (42 earlier + 11 new), loopback HTTP smoke, Python compilation, three JS syntax checks, and fictional showcase seeding. One intermediate test incorrectly counted observations across projects; assertion corrected. Visual/browser QA not verified. No live provider sandbox tested.

## Remaining phase 05 gates
Real GitHub App and Workspace OAuth authorization, scoped remote fetch, webhook HMAC verification of bounded raw bytes, provider token storage/rotation, true sync cursors, reconciliation of missed events and source ACL changes, durable worker scheduling, and live sandbox validation. Production privacy, security and infrastructure controls remain pending. Local checkpoint counts accepted deliveries, not remote coverage.

Next: phase 06 exact/near-duplicate and similarity analysis, calibrated false positives, explainable candidate matches, restricted review and no automatic misconduct verdicts.

Executable cumulative release and detailed API contract delivered separately. This public repository contains non-sensitive documentation only.
