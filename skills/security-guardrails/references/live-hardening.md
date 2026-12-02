# Live hardening without collateral damage

## Map before changing

Map each public hostname/listener through DNS/CDN/tunnel/gateway to the actual
application. Include direct legacy ports, IPv6, databases, caches, management
interfaces, container networks, external frontends and intentionally inactive
services. A guard on one ingress path does not cover an alternate path.
Record health, versions, start times, mount/volume identities, resource headroom,
effective settings and existing guards. Do not print secrets from configuration.

## Choose scoped controls

- Derive client identity from verified trusted proxy hops, not arbitrary headers.
  Check which headers the application actually reads. Do not trust a CDN header
  from all public peers. Validate origin/tunnel provenance and spoof resistance
  end-to-end; network ownership alone is not authenticated origin identity.
- Use per-site/account/action buckets and conservative, measured bursts. Keep
  uploads, devices, shared networks, OAuth, webhooks, ACME and health probes
  functional. Exempt a verified protocol/route when warranted, not every request
  carrying a client-chosen Upgrade header.
- Base automatic temporary bans on repeated high-confidence, deduplicated
  evidence. Use finite expiry, capacity bounds, explicit scope and unban with
  suppression. Reconcile expiry even if collection fails. Ordinary browsing,
  assets, arbitrary 404s and unverified proxy IPs are not sufficient evidence.
- Deny sensitive files/repositories and unnecessary diagnostics at the correct
  layer, without blindly blocking legitimate downloads or developer APIs.
  A selective signature list is not a complete WAF or authorization control.
- Keep security evidence private and sanitised. Account for error logs, traces
  and upstream logs. Preserve explicit privacy exclusions. Distinguish periodic
  retention targets from hard quotas, and handle collector/rotation failures.
- Respect existing controls/report ledgers. Introduce neither duplicate bans nor
  duplicate reporting. Configure explicit alert destinations, caps/cooldowns and
  intent-first send tracking; verify delivery without fabricating an incident.

## Apply as a controlled transaction

Prepare an explicit file/resource allowlist and before/after hashes. Secure the
rollback copy and establish who else can write/reload the shared configuration.
Use compatible locks with consistent acquisition order; a container fingerprint
does not detect concurrent edits to a mounted configuration file.

Validate candidate configuration before activation. Respect filesystem and
bind-mount semantics: atomic file replacement can leave a single-file mount
pointing at its old inode. Do not solve this by blindly recreating production.
On failure, restore the task's changes without overwriting concurrent work.
A rollback that fails validation must leave a recoverable configuration and
preserve the pre-rollback active state. Recheck the rollback's own dependencies.

Use graceful reloads where supported and authorised. Coordinate disruptive
restarts, transport changes, credential rotation and data-loss decisions. Do not
use broad prune/reset commands, reinstall over existing state, unpin host keys,
resume deliberately stopped services or upgrade unrelated components.

## Acceptance checks

Use isolated loopback/synthetic fixtures for burst limits, temporary blocking,
expiry, unban, malformed input and report deduplication. Label verification
traffic; never fabricate customer transactions or attack third parties.

Verify normal browsing, authorized login, representative upload/download,
API responses, OAuth/webhooks, WS/SSE and ACME as relevant and permitted. Where
credentials or a safe protocol are absent, mark the workflow untested, not passed.
Check both gateway-observed and upstream-observed IP/header behaviour. Confirm
log sanitisation/access controls, retention failure handling and alert outcomes.

Compare final state against baseline, including newly appearing/disappearing
resources. Investigate concurrent deployments instead of attributing them to
your work or undoing them. Keep a matrix for every discovered project, including
unprotected alternate ingress and externally controlled components.

Do not ship a universal firewall rule, threshold, provider allowlist or deployment
script from an example. Build the environment-specific change after discovery.
