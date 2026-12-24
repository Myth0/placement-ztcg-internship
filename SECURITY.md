# Security Policy

## Supported Version

This repository is an internship learning project. Security fixes are applied to the latest version on the `main` branch.

## Reporting a Vulnerability

If you find a security issue in this repository, please do not open a public issue with exploit details. Contact the repository owner privately through GitHub and include:

- a short description of the issue;
- the affected file or component;
- steps to reproduce it safely;
- the possible impact;
- a suggested fix, if available.

Please allow reasonable time for the issue to be reviewed and fixed before public disclosure.

## Secret Handling Rules

- Real secrets must never be committed to this repository.
- `.env` files, private keys, access tokens, passwords, and cloud credentials are blocked through `.gitignore` and scanned with gitleaks.
- Secrets for real applications must be stored in environment variables or a secrets manager.
- If a secret is accidentally exposed, it must be revoked and rotated immediately; deleting the commit alone is not enough.
- Only synthetic data is used for logs and examples in this project.

## Secure Development Practices

- Keep dependencies updated.
- Review pull requests before merging.
- Protect the `main` branch.
- Run secret scanning before merging.
- Use least-privilege access for tokens and automation.
