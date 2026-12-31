# placement-ztcg-internship

Security lab repository for the Placement.pk Cloud Security & DevSecOps
Internship (Week 1: Threat Modeling & Secret Hygiene).

## What is in this repo

- `.gitignore` — Python template hardened to block secrets: `.env` files,
  PEM/private keys (`*.pem`, `*.key`, `id_rsa`), credentials and token files.
- `.gitleaks.toml` — secret-scanning configuration (default rules plus custom
  rules for generic API keys, bearer tokens and private key blocks).
  Synthetic decoy tokens are allowlisted only under `tests/`.
- `SECURITY.md` — vulnerability disclosure policy with scope, reporting
  channel, response SLA and coordinated disclosure terms.
- `generate_logs.py` — deterministic synthetic SIEM log generator producing
  JSON-lines events: normal baseline traffic, failed logins (auth failures)
  and IDOR probes. No real user data is used.

## How to run the log generator

```bash
python generate_logs.py --count 100 --seed 42 --output synthetic_logs.jsonl
head synthetic_logs.jsonl
```

The fixed `--seed` makes the output deterministic: the same command always
produces the same logs, which makes tests and reviews reproducible.

## How to scan for secrets

```bash
gitleaks detect --source . --config .gitleaks.toml --verbose
```

A clean scan should report no leaks. Never commit real passwords, API keys
or tokens — use environment variables and keep `.env` out of Git.

## Recommended branch protection for `main`

- Require a pull request before merging
- Require at least 1 approving review
- Require status checks to pass (secret scan) before merging
- Block force pushes and branch deletion
- Require conversation resolution before merging
