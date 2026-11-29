# v0.4.0 / Engineering record

## Phase 03 — Contribution intelligence
The local implementation derives a deterministic claim ID from tenant, project, artifact, version, actor and role. The projection is rebuilt from append-only evidence claims; the synchronous reconciliation records outbox checkpoints and can recover from projection loss. It is not a durable production worker. The passport exposes only the current user's claims in accessible projects. The project graph connects contributors, roles and artifact versions. No productivity ranking or author-verification score is calculated.

Credit revisions reference existing claim tuples through composite foreign keys. A current project member drafts a revision with an expected revision number, selected claim IDs and a note. The latest draft author submits; a listed contributor may acknowledge. All listed actors' acknowledgements move the statement to acknowledged. Subsequent submitted revisions supersede earlier ones without editing prior records. An omitted contributor can raise a confidential report.

## Phase 04 — Employee protection
Case flow: filed -> assigned -> notice -> response -> decision -> appealed -> appeal_assigned -> appeal_notice -> appeal_response -> appeal_decision. Filed reports may be withdrawn before assignment. Responses are appended events. Each case is linked to a previously submitted credit revision. 
- Reporter can read own intake even after project access is revoked, provided their organization session remains active.
- Respondent cannot see the case until a separate shared notice is issued. The original narrative and private appeal grounds are not returned to the respondent automatically.
- Unassigned reviewers see only queue ID, state and date. Dedicated reviewer role, independence attestation and no current project membership, claims or stewardship required. The hierarchy is not independently verified.
- Reviewer must issue notice and receive a response before a reasoned decision. A decision can request a revised statement or no change. No historical receipt is rewritten. A later submitted revision clears the pending revision indicator, not proof of resolution.
- Either party can appeal once; a different dedicated role handles the appeal. The non-appellant responds to a separate shared notice.
- Case evidence is restricted to statement metadata and, for permitted parties, reporter claims captured before filing. Raw content is quarantined.
- No general administrator or manager case browsing.

## API inventory
- GET /api/contributions/passport
- GET /api/projects/{p}/contributions
- GET, POST /api/projects/{p}/credits
- POST /api/projects/{p}/credits/submit
- POST /api/projects/{p}/credits/acknowledge
- GET, POST /api/protection/cases
- GET /api/protection/cases/{c}
- GET /api/protection/cases/{c}/evidence
- POST /api/protection/cases/{c}/assign
- POST /api/protection/cases/{c}/notice
- POST /api/protection/cases/{c}/response
- POST /api/protection/cases/{c}/decision
- POST /api/protection/cases/{c}/appeal
- POST /api/protection/cases/{c}/withdraw

All routes use session authentication, scoped authorization; mutations require CSRF. Migrations 003 and 004 are additive. Never share or commit local database/key files.

## QA / 29 Nov 2026
42 tests passed (32 original + 10 new). Live local HTTP smoke, Python compilation, JS syntax and synthetic showcase seed passed. Browser navigation blocked by environment administrator policy. No visual QA, accessibility certification, production security review or remote CI run yet.

## Pending
Durable workers/retries; production hierarchy checks, case recusal/reassignment and escalation, due dates, privacy rights/retention, legal hold, case access logging, granular redacted evidence disclosure, secure notifications, independent timestamp/key custody, production database and scanner. The current implementation is a bounded local development increment, not a completed enterprise pilot. Next: source integration engineering, scope review, provider identity mapping and reconciliation.

Executable source and full local documentation are in the cumulative v0.4.0 release archive delivered separately. This public repository records non-sensitive release documentation only.
