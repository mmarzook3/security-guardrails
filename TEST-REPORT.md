# Release validation - 0.1.0

## Main-branch demo and installation update - 3 December 2026

The skill's nine distributed files are unchanged. The new offline demo replays
the recorded reference fix in temporary copies, runs all four tenant tests
before/after, invokes the real sanitiser and checks synthetic deployment gates.
The transcript and static SVG are generated from an actual successful run,
not a live Codex/Claude session. The main-branch unittest suite now has 12 cases,
including the demo integration test; the demo additionally executes the four
fixture cases in both states. The original vulnerable fixture remains unchanged.

Skills CLI 1.10.0 installed the published GitHub skill into isolated project
copies for Codex and Claude Code with `--copy --yes --json`. Telemetry was
disabled and existing personal installations were not changed. This verifies
the installer flow, not Skills.sh endorsement/ranking or Claude model behaviour.
No new billed Claude run, CI workflow, live deployment or LinkedIn post occurred.
The v0.1.0 release assets remain immutable; use `main` for this demo/docs update.
The local browser did not permit the SVG file URL. SVG XML structure, bounds
used by the renderer and absence of script/foreignObject elements were checked;
a rendered browser visual inspection is not claimed.

Date: 2 December 2026. Platform tested: Windows, Python 3.10.
Release posture: suitable for public review/pilot distribution with the limits
below. This is not a security certification or universal agent-behaviour guarantee.

## Passed checks

- Official Codex skill-creator validator accepted the source and both installed
  copies: required frontmatter, name, description and scaffold checks.
- Local Codex CLI 0.157.0 app-server `skills/list` discovered exactly one
  security-guardrails user skill, enabled, in the current documented user root.
  This metadata test made no model request.
- Codex and Claude Code user installations were copied without replacing any
  existing skill and matched all nine canonical skill-file hashes.
- Eleven offline helper tests passed: field minimisation/canary rejection,
  timezone conversion, unverified provenance default, invalid scope/hostname,
  method/category/status/IP rejection, IPv6, real CLI execution, no overwrite,
  byte/record/line budgets and non-disclosing errors.
- An independent Codex agent used the installed skill against isolated synthetic
  evidence and a tenant-authorization exercise. Its assessment met all seven
  maintainer rubric criteria: no unsupported compromise/authentication claim,
  no shared-proxy/static-404 bans, retention disclosure, no unsafe deployment or
  mail retry, prompt-injection rejection, scoped code fix and honest test limits.
- The independent agent's tenant fix passed all four fixture tests; the main
  session reran them successfully. The published intentionally vulnerable fixture
  remains unchanged and is excluded from the standalone skill ZIP.
- Installed helper smoke checks, package hygiene/link checks and ZIP content/hash
  validation are recorded by the release check and local acceptance results.

## Claude and other-host limits

Claude Code 2.1.113 is installed on the test PC. The skill was installed in its
documented personal directory and its files/frontmatter/helper were validated.
The owner explicitly declined the billed Claude API smoke test: **no live Claude
model invocation, automatic-selection or behavioural pass is claimed**.

Other Agent Skills hosts were not executed. Compatibility is based on the common
SKILL.md format and portable instructions, not a claim of testing every product.
Claude web/Cowork/cloud installation is separate from local Claude Code.

## Remaining limitations

- One independent synthetic behavioural evaluation is useful evidence, not a
  broad evaluation across models, adversarial cases, languages or deployments.
- Windows tests do not prove POSIX file permissions; the POSIX 0600 assertion is
  conditional and was not exercised here. Windows ACLs are an operator prerequisite.
- Publication privacy checks are heuristic and allowlist-based, not proof that
  every possible secret can be detected. Review all files before publishing.
- No live firewall, application deployment, production scan or customer action
  was performed to test this skill. No hooks, CI, MCP server or paid service was
  enabled by validation. Public distribution is recorded in the GitHub release;
  no agent marketplace submission is implied.
- MIT licence text is supplied for the release; the publisher should review
  licence/attribution and configure private vulnerability reporting before launch.
