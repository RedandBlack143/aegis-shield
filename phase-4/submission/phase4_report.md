# Aegis Shield — Phase 4 Submission Report (Days 16 to 20)

<div class="meta-box">
<strong>Name:</strong> Prem Kumar N &nbsp;|&nbsp; <strong>Track:</strong> Cybersecurity &nbsp;|&nbsp; <strong>Phase:</strong> Phase 4 — Go-Live, Harden, Publish &amp; Sign-Off (Days 16–20)<br>
<strong>GitHub Repository:</strong> <a href="https://github.com/RedandBlack143/aegis-shield">https://github.com/RedandBlack143/aegis-shield</a><br>
<strong>Phase &amp; Release Tags:</strong> <a href="https://github.com/RedandBlack143/aegis-shield/releases/tag/phase-4"><code>phase-4</code></a> &amp; <a href="https://github.com/RedandBlack143/aegis-shield/releases/tag/v1.0.0"><code>v1.0.0</code></a> &nbsp;|&nbsp; <strong>Live Hub:</strong> <a href="https://aegis-security-hub-sr39.onrender.com/">https://aegis-security-hub-sr39.onrender.com/</a>
</div>

## 1. Phase 4 Task Completion & Evidence Summary

| Task | Scope | Status | Primary Verified Evidence (Clickable Link / Artifact) |
| :-: | :--- | :-: | :--- |
| **Task 16** | Risk Register & ISO 27001 / DPDP Act 2023 Compliance Mapping | **Done** | [Risk Register & Compliance](https://github.com/RedandBlack143/aegis-shield/blob/main/phase-4/Task16/Task16_Risk_Register_and_Compliance.md) · [Hub Risk Page](https://aegis-security-hub-sr39.onrender.com/risk-register/) |
| **Task 17** | Live Aegis Security Hub (MkDocs Material on Render) | **Done** | [Live Hub (`HTTP 200` on all 11 routes)](https://aegis-security-hub-sr39.onrender.com/) · [Hosting Comparison](https://aegis-security-hub-sr39.onrender.com/hosting/) |
| **Task 18** | 5 Prioritized Security Fixes + Before/After Verification | **Done** | [Remediation & Retest Hub Page](https://aegis-security-hub-sr39.onrender.com/remediation/) · [Evidence Folder](https://github.com/RedandBlack143/aegis-shield/tree/main/phase-4/task-18/evidence) |
| **Task 19** | Penetration Test Report (`AS-19`) & 1-Page Executive Brief | **Done** | [Pentest Report PDF (17 pp., 14 CVSS findings)](https://aegis-security-hub-sr39.onrender.com/assets/Aegis_Shield_Pentest_Report.pdf) · [1-Page Brief PDF](https://aegis-security-hub-sr39.onrender.com/assets/Aegis_Shield_Executive_Brief.pdf) |
| **Task 20** | Staff Awareness Guide, Go-Live Verdict, `v1.0.0` & Final Challenge | **Done** | [2-Page Awareness PDF](https://aegis-security-hub-sr39.onrender.com/assets/Aegis_Shield_Staff_Awareness_Guide.pdf) · [Go-Live Recommendation](https://aegis-security-hub-sr39.onrender.com/go-live-recommendation/) · [Final Challenge Branch](https://github.com/RedandBlack143/aegis-shield/tree/feat/automated-security-gate) |

## 2. Proof It Works — Verification Metrics & Automated Checks

| Control / Verification Check | Before (Baseline) | After (Hardened & Verified) | Evidence / Checker Output |
| :--- | :--- | :--- | :--- |
| **Nginx OWASP Security Headers** | 0 / 5 headers present | 5 / 5 headers enforced (`CSP`, `XFO`, `XCTO`, `Referrer`, `Permissions`) | `curl -I http://127.0.0.1:8080` (`fix1_fix2_after.png`) |
| **Login Brute-Force Rate Limit** | Unlimited rapid POSTs (`HTTP 401/200`) | Throttled to **`HTTP 429`** (`5r/m`, `burst=3`) | Burst test script (`fix1_fix2_after.png`) |
| **IAM Access Hygiene Audit** | **17 violations** (6 leavers, 5 dormant, 2 shared, 1 no-MFA admin, 3 priv-creep) | **`Total Violations Found: 0`** | `iam_audit.py iam_users_after.csv` (`fix3_iam_after.png`) |
| **Python SAST Security Scan** | **4 Semgrep findings** (hardcoded key, MD5, `pickle` RCE, `0.0.0.0`) | **`0 findings`** clean scan | `semgrep` & `bandit -ll` (`fix4_semgrep_after.png`) |
| **Payroll RBAC / IDOR Suite** | Unauthenticated & cross-user reads succeeded (`200`) | **`4/4 pytest passed`** (`401`/`403` enforced) | `pytest -v test_rbac_fix5.py` (`fix5_rbac_after.png`) |
| **Live Security Hub & CI Gate** | Static local markdown only | **11/11 Render routes `HTTP 200`** + 3/3 green GitHub Actions runs | `mkdocs build --strict` (0.22s) + `.github/workflows/security-gate.yml` |

<table class="img-grid">
<tr>
<td><img src="phase-4/task-18/evidence/fix1_fix2_after.png" alt="Nginx headers and rate limit"><div class="cap">Fix 1 &amp; 2: Nginx security headers &amp; HTTP 429 login rate limit</div></td>
<td><img src="phase-4/task-18/evidence/fix3_iam_after.png" alt="IAM audit 0 violations"><div class="cap">Fix 3: IAM access review cleanup — Total Violations Found: 0</div></td>
</tr>
<tr>
<td><img src="phase-4/task-18/evidence/fix4_semgrep_after.png" alt="Semgrep 0 findings"><div class="cap">Fix 4: Semgrep SAST verification — 0 security findings</div></td>
<td><img src="phase-4/task-18/evidence/fix5_rbac_after.png" alt="Pytest RBAC 4 of 4 passed"><div class="cap">Fix 5: Server-side RBAC/IDOR enforcement — 4/4 pytest passed</div></td>
</tr>
</table>

<div class="wide-shot">
<img src="phase-4/task-20/ci_gate_green.png" alt="GitHub Actions green runs">
<div class="cap">Final Challenge (feat/automated-security-gate): 3/3 green passing CI/CD Security Gate runs on GitHub Actions</div>
</div>

## 3. Go-Live Recommendation & Final Challenge Summary

* **Final Go-Live Verdict (`Aura Workforce`):** **READY WITH CONDITIONS**. Staging and monitoring controls are verified, while live production employee PII and payroll onboarding remain held until five pre-launch gates (`G-1` through `G-5`) close—chief among them replacing the upstream legacy login SQL injection (`PT-01`, CVSS 9.8 Critical) with parameterized queries and closing the exposed `/ftp` directory (`PT-06`, CVSS 7.5 High).
* **Final Challenge (`feat/automated-security-gate`):** Built without a step-by-step guide on its own feature branch and merged cleanly into `main`. It adds `.github/workflows/security-gate.yml`, running **nightly (02:00 UTC)** and on every push/PR to execute `pytest` RBAC tests, `iam_audit.py` (`0` violations gate), `bandit -ll` SAST, and `pip-audit` dependency CVE scanning—verified with 3 consecutive passing runs on GitHub Actions.

## 4. What I Learned (In My Own Words)

Phase 4 shifted my perspective from finding individual bugs to owning an entire security decision end to end. Mapping technical findings to ISO 27001, India's DPDP Act 2023, and CVSS v3.1 business impact showed me how engineers and executives evaluate the same risk very differently. Writing a jargon-free one-page executive brief and a two-page staff guide forced me to explain risk simply instead of hiding behind tool output. Most importantly, proving fixes with repeatable tests—and then locking them into an automated CI/CD security gate—taught me that security is a continuous verification habit, not a one-time report.

## 5. Problems I Hit and How I Solved Them

* **Hosting a Live Hub From a Private Repository:** GitHub Pages required a public repo on a free personal account. I compared four static hosts and deployed MkDocs Material on **Render**, publishing only the built sanitized `site/` folder over HTTPS while keeping the vulnerable lab private.
* **GitHub Actions Push Rejection (`workflow` Scope):** Pushing `.github/workflows/security-gate.yml` failed because the cached HTTPS Personal Access Token lacked the `workflow` scope. I identified `credential.helper=store`, cleared `~/.git-credentials`, updated the token with both `repo` and `workflow` scopes, and pushed both the feature branch and `main` cleanly.
* **PDF Pagination & Public Asset Access:** Both the Executive Brief and Awareness Guide initially overflowed their strict page limits (1 and 2 pages), and linking PDFs only to a private GitHub repo blocked external Hub visitors. I tuned CSS margins/typography to hit exact page counts (`pdfinfo` verified) and copied public-safe PDFs directly into `hub/docs/assets/` for direct Render hosting.

## 6. What I Would Improve Next

1. **Close Upstream Pre-Launch Gates (`G-1`–`G-5`):** Replace raw SQL login concatenation (`PT-01`) with parameterized queries, restrict `/ftp` downloads (`PT-06`), enforce expiring signed password-reset tokens (`PT-08`), and revoke JWTs server-side on logout (`PT-12`).
2. **Production Key & Identity Automation:** Move the Fernet payroll encryption key out of local environment files into a managed KMS/Vault with scheduled key rotation, and wire HR termination events directly to IT identity provisioning so leaver accounts are disabled within an hour automatically.
3. **Expand SIEM & CI Coverage:** Add a dedicated Wazuh rule correlating Nginx `HTTP 429` brute-force spikes with successful admin logins, and promote `pip-audit` to a blocking CI check once pinned dependency baselines are locked.
