# Aegis-Shield — WorkforceOS Security Engineering

* **Candidate:** Prem Kumar N
* **Track:** CyberSecurity
* **GitHub Repository:** <https://github.com/RedandBlack143/aegis-shield>
* **Live Aegis Security Hub (Render HTTPS):** <https://aegis-security-hub-sr39.onrender.com/>
* **Final Demo Video (Unlisted):** <https://drive.google.com/drive/folders/1K6sw5CkgF5hZoWJWMh86zZrIJEDc9bRj?usp=drive_link>
* **Release & Phase Tags:** `v1.0.0`, `phase-4`, `phase-3`, `phase-2`, `phase-1`
* **Final Go-Live Verdict:** **READY WITH CONDITIONS** *(5 Pre-Launch Gates `G-1`–`G-5`)*

## Project Overview

**Aegis-Shield** is a four-phase security engineering, vulnerability assessment, threat detection, incident response, and governance initiative designed to secure the **WorkforceOS** HR and payroll platform for **Aura Workforce** (synthetic local lab). This consolidated repository contains all deliverables, source code, scripts, configurations, live documentation hub files, CI/CD security gates, and verification evidence across **Phases 1 through 4 (Tasks 1–20 + Final Challenge)**, structured into dedicated phase and task directories for review.

## Repository Structure

```text
aegis-shield/
├── README.md
├── RELEASE_NOTES.md
├── LAB_RULES.md
├── docker-compose.lab.yml
├── .gitignore
├── .github/
│   └── workflows/
│       └── security-gate.yml          # Final Challenge: Nightly & on-push CI Security Gate
├── phase-1/
│   ├── Task1/
│   │   ├── Task1_Aegis_Data_Classification_Worksheet.csv
│   │   └── Task1_data_classification_summary.md
│   ├── Task2/
│   │   ├── Task2_Architecture_DFD.png
│   │   └── Task2_Threat-Model-Report.pdf
│   ├── Task3/
│   │   ├── Task3_TOOLS.md
│   │   ├── Task3_peer_review_feedback.md
│   │   ├── Task3_policy_pack.md
│   │   └── Task3_scan.sh
│   ├── Task4/
│   │   ├── Task4_dvwa_running.jpg
│   │   ├── Task4_isolation_proof.jpg
│   │   ├── Task4_juice_shop_running.jpg
│   │   └── lab_setup_guide.md
│   └── Task5/
│       ├── Task5_AS-06_RBAC_Conflicts.md
│       ├── Task5_Aegis_RBAC_Matrix_Completed.csv
│       └── Task5_access_review_report.md
├── phase-2/
│   ├── Task6/
│   │   └── Task6_AS-06_Pytest_Results.png
│   ├── Task7/
│   │   ├── Task7_F-01_Weak_Passwords.png
│   │   ├── Task7_F-02_Missing_Lockout.png
│   │   ├── Task7_F-03_Insecure_Password_Reset.png
│   │   ├── Task7_F-04_Session_Not_Invalidated.png
│   │   └── Task7_F-05_MD5_Cracked.png
│   ├── Task8/
│   │   ├── Task8_Encryption_Demo.png
│   │   ├── Task8_data_protection.py
│   │   └── Task8_key_management_note.md
│   ├── Task9/
│   │   ├── Task9_Admin_Login.png
│   │   ├── Task9_Crypto_Failure.png
│   │   ├── Task9_FTP_Exposed.png
│   │   ├── Task9_Findings.md
│   │   ├── Task9_Negative_Cart.png
│   │   ├── Task9_OWASP_Test_Plan.md
│   │   ├── Task9_SQLi_Login.png
│   │   ├── Task9_StackTrace_500.png
│   │   ├── Task9_Vulnerable_Components.png
│   │   ├── Task9_Zero_Star.png
│   │   ├── gitleaks-report.json
│   │   ├── task9_vulnerability_report.md
│   │   ├── zap-report.json
│   │   └── zap.yaml
│   └── Task10/
│       ├── Task10_triage.md
│       ├── nmap_scan.txt
│       └── zap_report.html
├── phase-3/
│   ├── Task11/
│   │   ├── Task11_BAC_Admin.png
│   │   ├── Task11_Prove_It.md
│   │   ├── Task11_SQLi_Auth_Bypass.png
│   │   └── Task11_XSS_Search.png
│   ├── Task12/
│   │   ├── Task12_Code_Review.md
│   │   ├── Task12_app.py
│   │   ├── Task12_bandit_after.txt
│   │   ├── Task12_semgrep_after.txt
│   │   └── test_rbac.py
│   ├── Task13/
│   │   ├── Task13_Demo_Output.txt
│   │   ├── Task13_Logging_Spec.md
│   │   └── Task13_audit_demo.py
│   ├── Task14/
│   │   ├── Task14_Dashboard.png
│   │   ├── Task14_Detections.md
│   │   ├── local_decoder.xml
│   │   └── local_rules.xml
│   └── Task15/
│       └── Task15_Playbooks_Tabletop.md
└── phase-4/
    ├── Task16/
    │   └── Task16_Risk_Register_and_Compliance.md
    ├── task-17/
    │   └── hub/                       # MkDocs Material site published on Render (11 routes)
    │       ├── mkdocs.yml
    │       └── docs/
    │           └── assets/            # Public-safe PDFs & Architecture DFD
    ├── task-18/
    │   ├── iam_audit.py
    │   ├── iam_users_before.csv
    │   ├── iam_users_after.csv
    │   ├── test_rbac_fix5.py
    │   └── evidence/                  # Before/after proof screenshots (fix1_fix2 – fix5_rbac)
    ├── task-19/
    │   ├── Aegis_Shield_Pentest_Report.pdf
    │   └── Aegis_Shield_Executive_Brief.pdf
    ├── task-20/
    │   ├── Aegis_Shield_Staff_Awareness_Guide.pdf
    │   └── final_recommendation.md
    └── submission/
        └── CyberSecurity_PremKumarN_Phase4_Report.pdf
```

## Phase Overview Table

| Phase | Tasks | Core Focus Area | Status |
| ----- | ----- | ----- | ----- |
| **Phase 1** | Tasks 1–5 | Data Classification (ASVS), STRIDE Threat Modeling, Security Policy Pack, Isolated Docker Lab, IAM Audit | Completed |
| **Phase 2** | Tasks 6–10 | RBAC Verification, Authentication Flaw Analysis, Cryptographic Data Protection, OWASP Top 10 & ZAP Assessments | Completed |
| **Phase 3** | Tasks 11–15 | Exploit PoCs, Static Analysis (Semgrep/Bandit) & RBAC Unit Tests, Tamper-Evident Logging, Wazuh SIEM, IR Playbooks | Completed |
| **Phase 4** | Tasks 16–20 + Challenge | ISO 27001 / DPDP Risk Register, Live Render Security Hub, 5 Verified Fixes, Pentest Report & Executive Brief, Go-Live Verdict & Automated CI Security Gate | Completed (`v1.0.0`) |

## Detailed Task Breakdown (Tasks 1 to 20)

### Phase 1: Security Architecture, Governance & Lab Foundation (`phase-1/`)

* **Task 1 — Data Classification & ASVS Mapping (`phase-1/Task1/`):**
  Classified 169 database columns across 11 WorkforceOS tables by sensitivity level (Public, Internal, Confidential, Restricted) and mapped them to OWASP ASVS security controls.
  * *Deliverables:* `Task1_Aegis_Data_Classification_Worksheet.csv`, `Task1_data_classification_summary.md`

* **Task 2 — Threat Modeling with STRIDE (`phase-1/Task2/`):**
  Designed the system architecture Data Flow Diagram (DFD) explicitly marking trust boundaries across user clients, the backend API, the AI service, and the database, accompanied by a comprehensive STRIDE threat analysis.
  * *Deliverables:* `Task2_Architecture_DFD.png`, `Task2_Threat-Model-Report.pdf`

* **Task 3 — Security Policy Pack & Tooling (`phase-1/Task3/`):**
  Authored organizational security governance policies, peer review documentation, toolchain specifications, and an automated baseline scanning shell script.
  * *Deliverables:* `Task3_policy_pack.md`, `Task3_TOOLS.md`, `Task3_peer_review_feedback.md`, `Task3_scan.sh`

* **Task 4 — Secure Isolated Lab Environment (`phase-1/Task4/`):**
  Deployed intentionally vulnerable web applications (OWASP Juice Shop and DVWA) using Docker bound strictly to `127.0.0.1` (`localhost`). Verified network isolation by confirming external LAN requests return `ERR_CONNECTION_REFUSED`.
  * *Deliverables:* `lab_setup_guide.md`, `Task4_isolation_proof.jpg`, `Task4_juice_shop_running.jpg`, `Task4_dvwa_running.jpg`

* **Task 5 — IAM Audit & RBAC Conflict Review (`phase-1/Task5/`):**
  Audited identity and access management logs against the HR validation vault, uncovering 6 active leaver accounts accessed post-termination and documenting Role-Based Access Control (RBAC) privilege conflicts.
  * *Deliverables:* `Task5_access_review_report.md`, `Task5_AS-06_RBAC_Conflicts.md`, `Task5_Aegis_RBAC_Matrix_Completed.csv`

### Phase 2: Active Vulnerability Assessment & Cryptographic Protection (`phase-2/`)

* **Task 6 — Automated RBAC Policy Testing (`phase-2/Task6/`):**
  Validated role-permission boundaries and resolved access control conflicts identified in Task 5 using automated `pytest` assertions.
  * *Deliverables:* `Task6_AS-06_Pytest_Results.png`

* **Task 7 — Authentication & Session Management Assessment (`phase-2/Task7/`):**
  Identified and documented five critical authentication and credential storage weaknesses: weak password policies (`F-01`), missing account lockout (`F-02`), insecure password reset flows (`F-03`), improper session invalidation on logout (`F-04`), and unsalted MD5 password hashes (`F-05`).
  * *Deliverables:* `Task7_F-01_Weak_Passwords.png` through `Task7_F-05_MD5_Cracked.png`

* **Task 8 — Cryptographic Data Protection & Key Management (`phase-2/Task8/`):**
  Developed a Python data protection module utilizing `cryptography.fernet` symmetric encryption and field-level masking for PII and payroll records, paired with a key lifecycle and rotation policy note.
  * *Deliverables:* `Task8_data_protection.py`, `Task8_key_management_note.md`, `Task8_Encryption_Demo.png`

* **Task 9 — OWASP Top 10 Manual & Automated Assessment (`phase-2/Task9/`):**
  Executed a structured OWASP Top 10 test plan against the isolated lab, capturing evidence of SQL Injection login bypasses, exposed FTP directories, cryptographic failures, negative cart business logic flaws, verbose 500 stack traces, vulnerable components, and secret scanning with Gitleaks and ZAP.
  * *Deliverables:* `Task9_OWASP_Test_Plan.md`, `Task9_Findings.md`, `task9_vulnerability_report.md`, `gitleaks-report.json`, `zap-report.json`, `zap.yaml`, and exploitation screenshots (`Task9_*.png`)

* **Task 10 — Network Reconnaissance & Automated Vulnerability Triage (`phase-2/Task10/`):**
  Performed Nmap service discovery and OWASP ZAP automated fuzzing, triaging raw scanner alerts to separate verified true positives (such as SQLi and CORS misconfigurations) from false positives.
  * *Deliverables:* `Task10_triage.md`, `nmap_scan.txt`, `zap_report.html`

### Phase 3: Static Analysis, Tamper-Evident Logging, SIEM & Incident Response (`phase-3/`)

* **Task 11 — Vulnerability Proof of Concepts (`phase-3/Task11/`):**
  Authored step-by-step Proof of Concept (PoC) documentation detailing root causes, business impact, and regression test criteria for three critical flaws: Authentication Bypass via SQL Injection, DOM-based Cross-Site Scripting (XSS) in the search bar, and Broken Access Control (BAC) exposing the administration panel.
  * *Deliverables:* `Task11_Prove_It.md`, `Task11_SQLi_Auth_Bypass.png`, `Task11_XSS_Search.png`, `Task11_BAC_Admin.png`

* **Task 12 — Code Review, Static Analysis (SAST) & RBAC Unit Suite (`phase-3/Task12/`):**
  Scanned the application codebase using **Semgrep** and **Bandit**, remediating 4 hardcoded secrets and 2 insecure deserialization flaws to achieve a zero-critical-finding baseline. Built a 10-test `pytest` RBAC test suite (`test_rbac.py`) achieving a 100% pass rate across Admin, Manager, Employee, and Guest personas.
  * *Deliverables:* `Task12_Code_Review.md`, `Task12_app.py`, `test_rbac.py`, `Task12_semgrep_after.txt`, `Task12_bandit_after.txt`

* **Task 13 — Tamper-Evident Audit Logging Schema (`phase-3/Task13/`):**
  Engineered a SHA-256 cryptographic hash-chained payroll audit logging specification (`prev_hash` linked to `curr_hash`). Validated tamper detection with a Python demonstration script that immediately raises `ALERT: Data tampering detected at ID 2!` when historical database records are altered.
  * *Deliverables:* `Task13_Logging_Spec.md`, `Task13_audit_demo.py`, `Task13_Demo_Output.txt`

* **Task 14 — Wazuh SIEM Custom Detections & Threat Hunting (`phase-3/Task14/`):**
  Deployed a single-node Wazuh SIEM Docker stack to ingest offline authentication and payroll CSV logs. Engineered custom XML regex decoders (`local_decoder.xml`) and correlation/frequency rules (`local_rules.xml`) that successfully detected **11 out of 13** planted attack scenarios (including mass payroll export Rule `100002` and brute-force spraying Rule `100007`).
  * *Deliverables:* `Task14_Detections.md`, `Task14_Dashboard.png`, `local_decoder.xml`, `local_rules.xml`

* **Task 15 — Incident Response Playbooks & Tabletop Exercise (`phase-3/Task15/`):**
  Authored three incident response playbooks (*Payroll Data Breach*, *Ransomware Infection*, and *Insider Salary Leak*) tied directly to Wazuh rule IDs, structuring the first 30 minutes of containment into 5-minute intervals and documenting operational gap remediations from a 45-minute tabletop exercise.
  * *Deliverables:* `Task15_Playbooks_Tabletop.md`

### Phase 4: Governance, Live Security Hub, Remediation, Reporting & Go-Live Sign-Off (`phase-4/`)

* **Task 16 — Risk Register & ISO 27001 / DPDP Act 2023 Compliance Mapping (`phase-4/Task16/`):**
  Consolidated all Phase 1–3 findings into a scored Enterprise Risk Register (`R-01`–`R-07`) with likelihood, business impact, owners, and residual controls mapped directly to **ISO/IEC 27001:2022 Annex A** and **India's Digital Personal Data Protection (DPDP) Act 2023**.
  * *Deliverables:* `Task16_Risk_Register_and_Compliance.md`, live Hub route `/risk-register/`

* **Task 17 — Live Aegis Security Hub (`phase-4/task-17/hub/`):**
  Built an 11-page **MkDocs Material** documentation hub and deployed it over HTTPS on **Render** (<https://aegis-security-hub-sr39.onrender.com/>), publishing only the sanitized static `site/` output and public-safe PDFs (`hub/docs/assets/`) while keeping the vulnerable lab repository private. Verified with `mkdocs build --strict` (`0.22s`) and `HTTP 200` on all 11 routes.
  * *Deliverables:* `phase-4/task-17/hub/mkdocs.yml`, live HTTPS Security Hub

* **Task 18 — Five Prioritized Security Fixes & Before/After Verification (`phase-4/task-18/`):**
  Implemented and independently retested five high-priority fixes with repeatable automated checks:
  1. **Nginx OWASP Security Headers:** `0/5` → `5/5` headers enforced (`CSP`, `X-Frame-Options: DENY`, `nosniff`, `Referrer-Policy`, `HSTS`).
  2. **Login Brute-Force Rate Limiting:** Nginx `limit_req` (`5r/m`, `burst=3`) throttling burst requests `05–10` to `HTTP 429`.
  3. **IAM Access Review Cleanup:** Remediated `17` identity violations (6 leavers, 5 dormant, 2 shared, 1 no-MFA admin, 3 privilege creep) → `Total Violations Found: 0`.
  4. **Python SAST Patching:** Fixed `4` Semgrep findings (hardcoded key, MD5, unsafe `pickle`, `0.0.0.0` bind) → `0 findings` across 187 rules.
  5. **Server-Side Payroll RBAC / IDOR:** Enforced `401`/`403` authentication and ownership checks → `4/4 pytest passed`.
  * *Deliverables:* `iam_audit.py`, `iam_users_after.csv`, `test_rbac_fix5.py`, `evidence/fix1_fix2_after.png` through `fix5_rbac_after.png`

* **Task 19 — Penetration Test Report (`AS-19`) & 1-Page Executive Brief (`phase-4/task-19/`):**
  Authored a formal 17-page Penetration Test Report scoring all **14 findings (`PT-01`–`PT-14`)** with CVSS v3.1 vectors, screenshots, and remediation dispositions, paired with a strictly 1-page jargon-free Executive Brief for leadership.
  * *Deliverables:* `Aegis_Shield_Pentest_Report.pdf`, `Aegis_Shield_Executive_Brief.pdf`

* **Task 20 — Staff Awareness Guide, Go-Live Verdict, `v1.0.0` Release & Final Challenge (`phase-4/task-20/` & `.github/workflows/`):**
  Created a 2-page non-technical Staff Security Awareness Guide, issued the formal **Go-Live Recommendation (`READY WITH CONDITIONS`)** holding live production employee PII until five upstream pre-launch gates (`G-1`–`G-5`) close (led by `PT-01` login SQLi and `PT-06` exposed `/ftp`), authored `RELEASE_NOTES.md`, and tagged `phase-4` and `v1.0.0`.
  * **Final Challenge (`feat/automated-security-gate`):** Independently engineered `.github/workflows/security-gate.yml` on its own feature branch and merged into `main`, running nightly (`02:00 UTC`) and on every push/PR to execute `pytest` RBAC tests, `iam_audit.py` (`0` violations gate), `bandit -ll` SAST, and `pip-audit` (verified with **4/4 green passing runs** on GitHub Actions).
  * *Deliverables:* `Aegis_Shield_Staff_Awareness_Guide.pdf`, `final_recommendation.md`, `RELEASE_NOTES.md`, `.github/workflows/security-gate.yml`, `CyberSecurity_PremKumarN_Phase4_Report.pdf`

## Environment Setup & Prerequisites

* **Operating System:** Kali Linux / Ubuntu Linux
* **Container Runtime:** Docker & Docker Compose
* **Python Version:** Python 3.10+

Create a local virtual environment and install the required packages before running verification scripts:

```bash
python3 -m venv venv
source venv/bin/activate
pip install pytest cryptography semgrep bandit pip-audit mkdocs-material
```

## How to Run and Verify

### 1. Start the Isolated Vulnerable Lab (Task 4)

```bash
docker compose -f docker-compose.lab.yml up -d
curl -I [http://127.0.0.1:3000](http://127.0.0.1:3000)
```

### 2. Run the Cryptographic Data Protection Demo (Task 8)

```bash
python3 phase-2/Task8/Task8_data_protection.py
```

### 3. Run the Automated RBAC Unit Test Suite (Task 12)

```bash
pytest phase-3/Task12/test_rbac.py -v
```

### 4. Run Static Application Security Testing — Semgrep & Bandit (Task 12)

```bash
semgrep scan --config auto phase-3/Task12/Task12_app.py
bandit -r phase-3/Task12/Task12_app.py
```

### 5. Run the Tamper-Evident Audit Logging Verification Script (Task 13)

```bash
python3 phase-3/Task13/Task13_audit_demo.py
```

### 6. Test Custom Wazuh SIEM Decoders and Rules (Task 14)

Copy `phase-3/Task14/local_decoder.xml` and `phase-3/Task14/local_rules.xml` into your Wazuh manager container and verify log parsing with `wazuh-logtest`:

```bash
sudo docker exec -it wazuh.manager /var/ossec/bin/wazuh-logtest
```

### 7. Verify Phase 4 Hardening Controls & Live Hub Build (Tasks 17, 18 & 20)

```bash
# Verify server-side payroll RBAC / IDOR enforcement (4/4 pass)
PYTHONPATH=. APP_MODULE=app_after pytest -v phase-4/task-18/test_rbac_fix5.py

# Verify IAM access review cleanup (Total Violations Found: 0)
python3 phase-4/task-18/iam_audit.py phase-4/task-18/iam_users_after.csv

# Verify strict MkDocs Security Hub build
mkdocs build --strict -f phase-4/task-17/hub/mkdocs.yml

# Confirm remote phase and release tags
git ls-remote --tags origin
```
