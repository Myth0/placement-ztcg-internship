# Placement ZTCG Internship — Cloud Security & DevSecOps

This repository contains my Week 1 deliverable for the Placement.pk Virtual Internship Programme (Cloud Security & DevSecOps track).

## Week 1 Task 1: Security Repo & Secret Scanner

The goal of this task is to set up a secure repository foundation with:

- hardened `.gitignore` rules to prevent accidental secret commits;
- a `gitleaks` configuration for secret scanning;
- a `SECURITY.md` policy for reporting vulnerabilities and handling secrets;
- branch-protection recommendations for the `main` branch;
- a deterministic synthetic security-log generator for safe practice data.

## Synthetic Log Generator

The generator creates realistic but fully synthetic authentication and API security logs. It uses a fixed random seed, so the same command always produces the same output. No real user data, passwords, tokens, or production information are used.

Run it with:

```bash
python3 src/generate_logs.py --count 100 --output logs/sample_security_logs.jsonl
```

Each line is a JSON object containing fields such as timestamp, event type, hashed user ID, source IP, endpoint, status code, user agent, request ID, and risk score.

## Secret Scanning

Run gitleaks locally with:

```bash
gitleaks detect --source . --config .gitleaks.toml --verbose
```

A GitHub Actions workflow is also included so secret scanning can run automatically on pushes and pull requests.

## Repository Structure

```text
.
├── .github/workflows/gitleaks.yml
├── .gitignore
├── .gitleaks.toml
├── SECURITY.md
├── docs/branch-protection.md
├── logs/sample_security_logs.jsonl
├── src/generate_logs.py
└── tests/test_generate_logs.py
```

## Security Notes

- Never commit real API keys, passwords, private keys, `.env` files, or cloud credentials.
- Use environment variables or a dedicated secrets manager for real secrets.
- Rotate any secret immediately if it is exposed.
- Synthetic data only is used in this repository.
