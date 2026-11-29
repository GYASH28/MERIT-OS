# MeritOS v0.6.0 / Phase 06 — Similarity intelligence

Cumulative local synthetic-data release; no external AI provider or live employee data.

## Implementation
- Additive SQLite migration 006 with append-only similarity candidates and contextual notes.
- Project-scoped scan of latest sealed version per artifact, up to 100 artifacts. Larger projects fail closed rather than silently sampling. Local Ed25519 signature and manifest bindings checked. Invalid receipts skipped and reported; unavailable key blocks scan.
- Groups matching registered SHA-256 digest and size, creates deterministic pair IDs, deduplicates repeat scans. Does not extract quarantined bytes or reverify current payload bytes. No independent timestamp or authorship inference.
- Paginated historical candidates, side-by-side registered metadata, receipt references, shared contextual notes, filters. Context notes never erase candidates and are not independent misconduct findings; confidential concerns belong in Protection.
- Offline lexical lab: NFKC/casefold tokenization, raw and normalized equality, word-set and trigram Jaccard, minimum length and explicit thresholds. Fixed fictional texts only; no semantic embeddings.

## API
POST /api/projects/{p}/similarity/scan
GET /api/projects/{p}/similarity?offset=0
POST /api/projects/{p}/similarity/{mid}/reviews
GET /api/projects/{p}/similarity/lab

Every operation rechecks project membership and session. Mutations require active project, CSRF and synthetic-only acknowledgement. No cross-project scans or private case content.

## Validation
61 automated tests passed (53 previous + 8 new); loopback HTTP smoke, Python compile, four JS syntax checks, synthetic showcase and ZIP integrity checks passed. Browser navigation blocked by administrator policy; visual and browser E2E QA pending.

Fixed 12-pair illustrative benchmark: 5 true positives, 0 false positives, 2 false negatives, 5 true negatives. Precision 5/5; recall 5/7. This is not independently validated or representative of real data. Labels describe content similarity candidates, never misconduct. Paraphrased and reordered pairs expose limitations of lexical matching.

## Pending gates
Authorized extraction and scanning, scalable asynchronous candidate retrieval, semantic models and independent holdout evaluation, rate limits, retention, independent reviewer routing; Phase 05 live provider integrations remain unfinished. Phase 07 must also cover enterprise identity, PostgreSQL tenancy, key custody, encryption, retention, dispute escalation, monitoring, accessibility, legal and security reviews. Do not publicly deploy the localhost backend or process real employee data.

Executable cumulative source and detailed documentation delivered separately; public repository contains non-sensitive documentation only.
