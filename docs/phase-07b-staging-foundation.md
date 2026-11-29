# MeritOS v0.7.1 — Phase 07B initial staging increment

The approved Phase 07A UI and cumulative local API are unchanged. A separate read-only synthetic staging gateway serves the approved offline snapshot; it never imports the writable application or mounts databases, signing keys or upload routes.

## Implemented
- Environment-configured random shared preview secret, constant-time credential comparison, strict host checking, GET/HEAD only, bounded invalid-credential throttle.
- No-store and noindex, script hash CSP, outbound connections denied, HSTS in explicit Render mode; no application API exposed.
- Minimal public health check, separate standalone deployment bundle, manual Render Blueprint, local HTTP smoke test, non-root container recipe, staging runbook and PostgreSQL migration execution plan.
- Local preview on loopback 8766; writable app remains loopback 8765.
- 76 cumulative automated tests passed (65 previous + 11 new), both actual loopback HTTP smoke tests passed, Python and JS syntax checks passed. YAML parsed locally. No remote CI, cloud deployment, container build or live browser E2E validated this increment.

## Boundaries
Shared Basic Auth is not individual enterprise identity. Hosting edge HTTPS, credential rotation, remote checks and separate review authorization are required. The snapshot contains only fictional records; role selection is not live authentication. No production employee data. Free Render storage is ephemeral, so the writable SQLite app is explicitly excluded from the review deployment.

The public repository continues to contain non-sensitive documentation only. Executable cumulative and staging-only archives are delivered separately. No remote service created or costs incurred. A dedicated private deployment repository or explicit public synthetic artifact approval is required before hosting the exact release.

## Remaining work
Phase 07B continuation: actual PostgreSQL migration, database-level RLS tests, private writable synthetic staging, secure identity and evidence storage, monitoring, remote deployment validation. Phase 07C: live workplace integration; 07D: semantic matching; 07E: governance/security; 07F: refinement/pilot. This increment is not production readiness.
