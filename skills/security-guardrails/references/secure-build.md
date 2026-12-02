# Secure-by-default development

Start from the application's data flows, users, assets and abuse cases. Choose
the controls that address its risks; this is not a requirement to add every
security product to every project. Prefer established framework/library security
mechanisms and current official guidance over custom cryptography or copied
configuration fragments. Identify unsupported dependencies and patch strategy.

## Design and implementation checks

| Boundary | Decisions and tests |
| --- | --- |
| Identity and sessions | Appropriate password hashing, MFA for privileged access where supported/approved, secure cookies, CSRF, session expiry/revocation, recovery tokens and enumeration resistance. Test failure paths without real customer accounts. |
| Authorization | Server-side permission checks for every protected action and object; deny by default; tenant isolation and ownership. Test another user's/tenant's object, role downgrade and stale session. UI hiding is not authorization. |
| Input and output | Schema validation, parameterised queries, safe template/output encoding, constrained deserialisation and safe subprocess arguments. Check error handling and injection boundaries. |
| Uploads and parsers | Private storage, authorization on download, size/time/decompression limits, content validation, safe names, traversal/symlink handling and parser isolation. Do not execute uploaded content or make buckets public for convenience. |
| Network and integrations | TLS verification, SSRF/egress controls where relevant, signed webhooks with replay protection, scoped service credentials and outbound timeouts. Preserve legitimate OAuth/webhook paths; do not retry side effects blindly. |
| Secrets and logs | Protected server-side secrets, minimal privileges, no frontend/build exposure, category-based security events and sensitive-field minimisation. Check access/error/application logs, traces, analytics and CI artifacts, not just access logs. |
| Abuse and availability | Layered account/IP/action limits based on measured traffic; trusted client attribution; quotas on expensive jobs, uploads and parser CPU/memory. Bounded queues, backoff and idempotency. No automatic ban of all failed requests. |
| Operations | Private databases/caches/admin APIs; bounded logs; health and startup readiness; encrypted backups plus tested recovery; safe migrations and rollback compatibility; accountable deploy permissions. |

## Verification and release

Use isolated fixtures, synthetic data and disposable resources whose names and
ownership are explicit. Keep production data out of test resets and reports.
Test both the permitted workflow and the meaningful denial case. Check browser
security and responsive flows when the change affects UI/session behaviour.

Run targeted tests first, then required release checks. A dependency scanner,
SAST result or lint pass alone does not establish authorization or tenant safety.
Select appropriate tools based on language and risk, not an exhaustive tool list.
Review false positives with evidence; do not suppress findings just to get green.

Document security assumptions and operating limits in the project. Reference
OWASP ASVS or the relevant platform baseline at a recorded version if useful;
do not claim certification or compliance without the corresponding assessment.
When a control is deferred by the owner, record the scope/expiry and remaining
risk, rather than silently enabling it or describing the project as hardened.
