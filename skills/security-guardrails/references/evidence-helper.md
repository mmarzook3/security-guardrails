# Offline evidence helper contract

Requires Python 3.10+ standard library only. It does not install packages, read
environment secrets, make network requests or execute subprocesses. Run it only
against authorised evidence, in a private directory. On POSIX it creates output
with mode 0600 (subject to a more restrictive umask). On Windows, the directory's
ACL determines access: establish and verify that ACL before processing evidence.

Input is UTF-8 JSONL, one normalised structured event per line. A trusted,
environment-specific adapter must extract these fields before raw logs reach
chat. The helper does not validate the adapter or prove the source's authenticity.

Required fields: `timestamp` (ISO 8601 with timezone), `host` (must match an
explicit `--host`), `source_ip` (IPv4/IPv6), `method`, `category`, `status`.
Optional `source_provenance`: connection, trusted-proxy, application-audit,
unverified (default). Provenance is a supplied label, not a verified assertion.

Allowed methods: GET, HEAD, POST, PUT, PATCH, DELETE, OPTIONS, OTHER.
Categories: ENV, REPOSITORY, DIAGNOSTIC, BACKUP, TRAVERSAL, AUTH, HOMEPAGE,
STATIC, API, HEALTH, OTHER. Paths, queries, credentials, arbitrary text,
headers, bodies, user/account IDs and unknown fields are not exported.

Example using documentation-only addresses and domains:

```json
{"timestamp":"2026-01-01T10:00:00Z","host":"app.example.test","source_ip":"198.51.100.17","method":"GET","category":"ENV","status":404}
```

```text
python scripts/sanitise_events.py --input events.jsonl --output safe-events.jsonl --host app.example.test
```

Replace example paths/host only with confirmed authorised targets. Output must
not already exist. Input and output must differ; direct symlinks are rejected.
This is not a filesystem sandbox and does not replace caller path validation.

Limits: 16 MiB input, 50,000 lines, 64 KiB per line. Budget overruns fail before
output creation; there is no silent truncation. Malformed/out-of-scope records
are rejected and counted without printing content. An empty accepted set is
not evidence of a safe system. Summaries include counts and output SHA256.
If an I/O failure or interruption occurs during writing, do not treat a remaining
output file as complete: require exit code zero and the successful summary/hash.

No verdict, ban, deduplication, authentication conclusion or network ownership
lookup is performed. Multiple identical rows may be distinct events. Private,
reserved and documentation IPs are retained, not assumed to be public attackers.
Even minimised IP/timestamp metadata may be personal data: keep it private and
set appropriate retention; publishing a hash does not anonymise original data.
