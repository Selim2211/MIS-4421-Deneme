# MIS 4441 – Topic 26 Demo

Autonomous Continuous Integration & Static Code Remediation.

Every Pull Request is scanned automatically:
- **Semgrep** (GitHub Actions) checks the code with the rules in `.semgrep/rules.yml` and blocks the PR if it finds a problem.
- **CodeQL** (GitHub code scanning) finds security alerts, and **Copilot Autofix** suggests AI fixes in the PR.
