# Final Challenge — Automated Nightly & On-Push Security Gate

**Branch:** `feat/automated-security-gate`  
**Author:** Prem Kumar N  
**Date:** November 21, 2026  

---

## 1. What I Decided to Build
I built an automated **CI/CD Security Gate & Nightly Dependency Scan** using GitHub Actions (`.github/workflows/security-gate.yml`) on its own feature branch (`feat/automated-security-gate`), then merged it into `main`.

## 2. Why I Chose This Improvement
During Task 18 and our Go-Live Recommendation, one of the biggest honest residual risks was **configuration and code drift**: manual one-time fixes (RBAC checks, IAM cleanups, and SAST patches) can quietly break again in future updates unless automated checks enforce them continuously. Adding a nightly and per-push workflow turns our manual Task 18 verification into a permanent guardrail.

## 3. What Was Built
The workflow runs automatically on every `push`, every `pull_request` to `main`, manually via `workflow_dispatch`, and **nightly at 02:00 UTC** via `cron`. It enforces four security gates:
1. **RBAC & IDOR Regression Gate (`pytest`):** Runs `test_rbac_fix5.py` against `app_after.py` to guarantee unauthenticated (`401`) and cross-employee (`403`) payroll access stays blocked.
2. **IAM Hygiene Gate (`iam_audit.py`):** Audits `iam_users_after.csv` and fails the build if violations rise above `0`.
3. **SAST Gate (`bandit -ll`):** Scans `app_after.py` for Medium/High Python security flaws (`pickle`, weak hashing, insecure bindings).
4. **Nightly Dependency Audit (`pip-audit`):** Audits Hub Python dependencies against known CVEs so newly disclosed library vulnerabilities surface automatically overnight.

## 4. Proof It Works
* **Local Verification:** Executed Gates 1–3 locally on branch `feat/automated-security-gate` (`4 passed` on Pytest RBAC, `Total Violations Found: 0` on IAM Audit, `0` Medium/High Bandit issues).
* **Live CI Execution:** Pushed branch `feat/automated-security-gate` and merged into `main`, triggering **Aegis Shield Automated Security Gate** in the GitHub Actions tab with a passing green run.
