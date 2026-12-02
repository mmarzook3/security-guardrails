# Security assessment and change record

## Scope and authority
Describe authorised systems, environment, owner, allowed changes, exclusions,
data-handling constraints and actual observation time in UTC.

## Project / trust-boundary matrix
| Project | Ingress and backing service | Existing/applied control | Verification | Gap/owner |
| --- | --- | --- | --- | --- |

## Findings
For each: confirmed/suspected/ordinary/unknown; severity with rationale;
sanitised evidence reference and hash; actual outcome; attribution/retention
limits; affected scope; remediation and approval status.

## Changes actually applied
Exact resources/files, safe configuration summary, thresholds, expiry,
exceptions, resource bounds, notification destination and concurrency controls.
Do not insert secrets or raw sensitive logs.

## Verification
Baseline and final states; positive/negative tests; failure/correction history;
concurrent changes; what was not tested and why. Synthetic and live results
must remain separate.

## Recovery and operations
Concrete rollback/unban commands for verified targets; prerequisites; validation;
what to do on rollback failure; evidence access/retention; future deployment
requirements; report send intent/outcome/message reference if applicable.

## Open decisions
Unresolved risks, missing access, necessary approvals and responsible follow-up.
Do not label an untested control or absence of indicators as complete security.
