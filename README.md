# Security Guardrails

**Help Codex and Claude investigate security risks and harden projects without
blindly breaking production.**

An MIT-licensed Agent Skill for secure development, incident triage and scoped,
reversible hardening. Skill version 0.1.0; the latest demo and documentation
are on `main`.

[Download v0.1.0](https://github.com/mmarzook3/security-guardrails/releases/tag/v0.1.0)
| [Validation and limitations](TEST-REPORT.md)
| [Private vulnerability reporting](https://github.com/mmarzook3/security-guardrails/security/advisories/new)

| When you need to... | The skill guides the agent to... |
| --- | --- |
| Build a security-sensitive feature | Check authentication, object/tenant authorization and meaningful denial tests |
| Investigate suspicious traffic | Separate probes, normal traffic and confirmed outcomes; minimise sensitive evidence |
| Harden an existing deployment | Discover real ingress paths, scope controls, prepare rollback and verify normal use |

It is **not** an antivirus, autonomous firewall, compliance certification or
guarantee of an attack-proof system. Installing it grants no server access and
changes no production settings. There are no hooks, paid services or telemetry
in this skill; the optional Python helper runs offline. The third-party
one-command installer has its own telemetry, described below.

## See it work

![Actual offline demo output: tenant tests improve from one of four to four of four, sensitive fields are removed, and deployment stays blocked. Not a live AI recording.](demos/demo.svg)

**This preview is generated from an actual offline demo run, not a staged AI
conversation.** It replays the reference fix from our earlier Codex evaluation,
runs the tests and evidence helper, and checks synthetic deployment gates.
No model API or live system is used.

```sh
git clone --depth 1 https://github.com/mmarzook3/security-guardrails.git
cd security-guardrails
python demos/run_demo.py
```

[Demo walkthrough and transcript](demos/README.md) | [Actual test coverage](TEST-REPORT.md)

## Install

### One command: Codex and Claude Code

With Node.js/npm and Git available, run this from the project where you want
the skill installed, and review the installer prompts:

```sh
npx skills@1.10.0 add mmarzook3/security-guardrails --agent codex claude-code --copy
```

This uses the third-party [Skills CLI](https://skills.sh/docs/cli), pinned to
the tested version. It installs project-level copies for both agents; add `-g`
only if you want user-level installation. Use `--agent codex` or
`--agent claude-code` for just one. Review any existing skill before replacing it.

The CLI may fetch the package/repository and contact its audit service. It
collects installation telemetry by default. To opt out, set
`DISABLE_TELEMETRY=1` before running it: `$env:DISABLE_TELEMETRY='1'` in PowerShell,
or `export DISABLE_TELEMETRY=1` in bash/zsh. Our isolated installation test used
telemetry opt-out; it was not used to manufacture leaderboard installs.
We do not claim a Skills.sh listing, audit endorsement or ranking from this test.
The Python/manual methods below do not use that CLI or its telemetry.

### Alternative: local Python installer

Requires Git and Python 3.10+ for the installer. It copies local files and checks
their hashes; it does not install dependencies, change permissions/settings,
enable hooks or access a model API. Review the downloaded files before running it.

```sh
git clone --depth 1 https://github.com/mmarzook3/security-guardrails.git
cd security-guardrails
```

For **Codex**:

```sh
python tools/install_local.py --host codex
```

For **Claude Code**:

```sh
python tools/install_local.py --host claude
```

Run both installer commands if you use both tools. On macOS/Linux, use `python3`
if `python` is unavailable. On Windows, `py -3` also works. Start a fresh agent
session after installation, then type the following in the **agent chat**, not
your shell:

```text
Codex:       $security-guardrails Review this project read-only first.
Claude Code: /security-guardrails Review this project read-only first.
```

If you see "Existing installation", the installer has deliberately stopped to
preserve your files. Follow the update instructions below; do not force an overwrite.

### Manual / project installation (no Python needed)

Review the files first. Copy only `skills/security-guardrails` into the relevant
user or project skill directory. Do not overwrite an existing installation
without reviewing its changes.

| Host | User installation | Invocation |
| --- | --- | --- |
| Codex (current documented location) | `~/.agents/skills/security-guardrails` | `$security-guardrails` |
| Codex environments using the legacy skill root | `~/.codex/skills/security-guardrails` | `$security-guardrails` |
| Claude Code | `~/.claude/skills/security-guardrails` | `/security-guardrails` |
| Other Agent Skills hosts | Host's documented skill folder | Explicitly request the skill by name |

Use only the Codex location recognised by your host to avoid duplicate discovery.
Reload/start a fresh session if it does not appear. Local installation is not
automatic installation into a cloud agent, Claude web/Cowork or marketplace.
`agents/openai.yaml` supplies optional Codex UI metadata; other hosts can ignore
it. No Claude-only tools or permission pre-approvals are required.

For a project-scoped installation, copy that same folder into
`.agents/skills/security-guardrails` for Codex, or
`.claude/skills/security-guardrails` for Claude Code, inside your repository.
Avoid installing the same skill at multiple scopes unless your host's resolution
rules are understood. Follow the host's normal workspace trust flow.

Alternatively, download `security-guardrails-0.1.0.zip` from the release and
extract its single `security-guardrails` directory into the appropriate skill
root. The release includes `SHA256SUMS.txt` for checking downloaded assets.
The source ZIP contains tests and packaging tools; the smaller skill ZIP is
the installable bundle. Installation alone does not harden any project.

### Update, remove and troubleshoot

- **Update:** download/review a new release, compare it with your installed
  folder, back up your own customisations privately, then replace only the
  `security-guardrails` folder. The installer will not merge or overwrite it.
- **Remove:** remove only the `security-guardrails` folder you installed and
  start a fresh session. Do not delete the whole `.agents`, `.codex` or `.claude`
  directory. This skill installs no background services or hooks to disable.
- **Not showing up:** check `SKILL.md` is directly inside the skill folder, not
  inside a second nested folder; check the host-specific location and reload.
  Legacy Codex environments can use `--host codex-legacy` instead of `codex`.
- **Permissions or missing access:** the skill does not grant access to servers
  or override approval prompts. Provide an authorised handover; never paste
  credentials or production logs into a public issue.
- **Claude web/Cowork/cloud:** local Claude Code installation does not install
  the skill into those products. Use their documented skill-upload mechanism.

## Examples

- "Use security-guardrails to design account recovery and tenant isolation for
  this application, implement the controls, and test the denial cases."
- "Use security-guardrails for a read-only review of this incident evidence.
  Distinguish confirmed findings from hypotheses; do not contact source IPs."
- "Use security-guardrails to harden the authorised deployment. Preserve
  uploads, OAuth, webhooks and WebSockets; prepare rollback before changes."

The skill does not replace AGENTS.md, CLAUDE.md, host permissions or explicit
user decisions. It applies to defensive requests, not every ordinary feature.

## Test and package

Python 3.10+ is required for tests/helper, not for reading the skill instructions.

```text
python -m unittest discover -s tests -v
python tools/release_check.py
```

The release check checks links, package hygiene and exact archive contents and
builds distributable ZIPs. Read `TEST-REPORT.md` for actual runtime/evaluation
coverage and limitations. Passing checks is not an independent security audit.
No CI workflow is included; adopting projects must apply their own CI policy.

`tests/fixtures/tenant_store.py` is deliberately insecure synthetic evaluation
code, not a project template. It is excluded from the standalone skill ZIP.

## Publish responsibly

Review the MIT licence and version, test in a non-production environment, and
publish only the allowlisted package/archive. Never include real incident
evidence, private topology, access files or model-run transcripts. This repository
contains only documentation/example domains and synthetic fixtures.

Preserve attribution and licence notices when redistributing. Use the verified
private reporting link in SECURITY.md for vulnerabilities, not public issues
containing credentials or real incident artifacts. Contributions should use
synthetic reproductions and include relevant tests and updated documentation.

## Format references (checked 2 December 2026)

- [Agent Skills specification](https://agentskills.io/specification)
- [Codex skill documentation](https://developers.openai.com/codex/skills/)
- [Claude Code skill documentation](https://code.claude.com/docs/en/skills)

Paths and host behaviour may change; verify the installed host rather than
assuming compatibility from a Markdown file alone.
