# GitHub DevSecOps Security Automation

## Overview

A Python inventory application demonstrating automated
security scanning, dependency management, vulnerability
remediation and protected pull request workflows.

## Security Controls

- GitHub Actions for continuous integration
- Pytest for functional and regression testing
- Bandit for static security analysis
- pip-audit for dependency vulnerability scanning
- Dependabot for automated dependency updates
- CodeQL for semantic code security analysis
- Secret scanning and push protection
- Branch rulesets enforcing mandatory security checks

## Local Setup

Requires Python 3.12.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

## Validation

```bash
python -m pytest -v --cov=src
bandit -r src/
pip-audit -r requirements.txt
```

## Security Remediation Results

| Metric | Before | After |
|---|---|---|
| Bandit findings | 1 | 0 |
| pip-audit findings | 6 | 0 |
| Dependabot alerts | 3 | 0 |
| Unit tests | 5/5 | 5/5 |
| Statement coverage | 100% | 100% |
| Hashing algorithm | MD5 | SHA-256 |

## Branch Protection

The main branch requires pull requests and successful
unit testing, static security scanning, dependency
scanning and CodeQL security validation.

Force pushes are blocked.

## Security Enforcement

Dependabot PR #3 demonstrated a blocked merge due to
a failing static security check.

Remediation PR #4 passed all five automated checks
and was successfully merged into main.
