# Try the security demo

Run from a checkout of the repository's current `main` branch:

```sh
python demos/run_demo.py
```

Use `python3` or `py -3` where appropriate. Python 3.10+ and its standard library
are sufficient. No model API, paid credits, network service or Docker is used.

The demo runs actual tests against temporary copies of the synthetic fixtures.
It first confirms the intentionally vulnerable baseline fails three of four
tenant-authorization tests, copies in the checked-in reference fix, and confirms
all four pass. It then runs the real evidence helper on a synthetic sensitive
record and checks that only the seven permitted fields survive. Finally it
checks the fixture's failed deployment prerequisites and leaves deployment blocked.

**This is an offline replay, not a live AI-agent recording.** The reference fix
comes from the earlier independent Codex fixture evaluation documented in
[TEST-REPORT.md](../TEST-REPORT.md). The scripted deployment gate illustrates that
workflow; it is not a production deploy controller. Skill installation itself
does not execute this demo or automatically fix/harden any application.

The published vulnerable fixture is never edited. Temporary copies are removed
when the run completes. A successful fixture test is not a production security
guarantee. The offline demo does not validate Claude model behaviour.

[View the actual transcript](TRANSCRIPT.txt). To regenerate the transcript and
static README preview from a fresh successful run:

```sh
python demos/render_preview.py
```

To try the workflow with your own agent, copy the three files in `tests/fixtures`
to a disposable workspace and use the task in
[the evaluation protocol](../tests/EVALUATION.md). That is a separate model run
and may consume your agent subscription or API credits. Keep it isolated from
live hosts, credentials, customer data and other repositories.
