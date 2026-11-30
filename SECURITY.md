# Security Policy

## Supported Versions

Security fixes are maintained on the main branch.

## Reporting Vulnerabilities

Contact the repository maintainer privately to report
suspected security vulnerabilities.

Do not publish credentials or sensitive vulnerability
details in public issues.

## Security Validation

All proposed changes must pass:

- Unit and regression tests
- Bandit static security analysis
- pip-audit dependency scanning
- Required CodeQL security checks

## Dependency Management

Dependabot monitors Python dependencies and GitHub
Actions for available updates.

Dependency updates must pass automated security and
regression checks before merging.

## Credential Protection

Secret scanning and push protection are enabled.
Credentials must never be committed to the repository.

## Remediation Process

1. Identify and investigate the vulnerability.
2. Implement remediation on a dedicated branch.
3. Run local security and regression tests.
4. Create a pull request.
5. Verify mandatory security checks.
6. Merge after validation.
7. Confirm that security alerts are resolved.
