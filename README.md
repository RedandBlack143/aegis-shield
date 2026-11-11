# Aegis-Shield — WorkforceOS Security Engineering

* **Candidate:** Prem Kumar N
* **Track:** CyberSecurity
* **GitHub Repository:** <https://github.com/RedandBlack143/aegis-shield>

## Project Overview

**Aegis-Shield** is a four-phase security engineering, vulnerability assessment, threat detection, and incident response initiative designed to secure the **WorkforceOS** HR and payroll platform. This consolidated repository contains all deliverables, source code, scripts, configurations, and verification evidence across Phases 1 through 3 (Tasks 1–15), structured into dedicated phase and task directories for review.

## Repository Structure

```
aegis-shield/
├── README.md
├── LAB_RULES.md
├── docker-compose.lab.yml
├── .gitignore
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
└── phase-4/        # Reserved for Phase 4 (Tasks 16–20)

```

## Phase Overview Table

| Phase | Tasks | Core Focus Area | Status | 
| ----- | ----- | ----- | ----- | 
| **Phase 1** | Tasks 1–5 | Data Classification (ASVS), STRIDE Threat Modeling, Security Policy Pack, Isolated Docker Lab, IAM Audit | Completed | 
| **Phase 2** | Tasks 6–10 | RBAC Verification, Authentication Flaw Analysis, Cryptographic Data Protection, OWASP Top 10 & ZAP Assessments | Completed | 
| **Phase 3** | Tasks 11–15 | Exploit PoCs, Static Analysis (Semgrep/Bandit) & RBAC Unit Tests, Tamper-Evident Logging, Wazuh SIEM, IR Playbooks | Completed | 
| **Phase 4** | Tasks 16–20 | Enterprise Risk Assessment Matrix, System Hardening, Live SOC Dashboard | Upcoming | 

## Detailed Task Breakdown (Tasks 1 to 15)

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
  Deployed a single-node Wazuh SIEM Docker stack to ingest offline authentication and payroll CSV logs. Engineered custom XML regex decoders (`local_decoder.xml`) and correlation/frequency rules (`local_rules.xml`) that successfully detected **11 out of 13** planted attack scenarios (including mass payroll export Rule 100002 and brute-force spraying Rule 100007).

  * *Deliverables:* `Task14_Detections.md`, `Task14_Dashboard.png`, `local_decoder.xml`, `local_rules.xml`

* **Task 15 — Incident Response Playbooks & Tabletop Exercise (`phase-3/Task15/`):**
  Authored three incident response playbooks (*Payroll Data Breach*, *Ransomware Infection*, and *Insider Salary Leak*) tied directly to Wazuh rule IDs, structuring the first 30 minutes of containment into 5-minute intervals and documenting operational gap remediations from a 45-minute tabletop exercise.

  * *Deliverables:* `Task15_Playbooks_Tabletop.md`

## Environment Setup & Prerequisites

* **Operating System:** Kali Linux / Ubuntu Linux
* **Container Runtime:** Docker & Docker Compose
* **Python Version:** Python 3.10+

Create a local virtual environment and install the required packages before running verification scripts:

```
python3 -m venv venv
source venv/bin/activate
pip install pytest cryptography semgrep bandit

```

## How to Run and Verify

### 1. Start the Isolated Vulnerable Lab (Task 4)

```
docker compose -f docker-compose.lab.yml up -d
curl -I http://127.0.0.1:3000

```

### 2. Run the Cryptographic Data Protection Demo (Task 8)

```
python3 phase-2/Task8/Task8_data_protection.py

```

### 3. Run the Automated RBAC Unit Test Suite (Task 12)

```
pytest phase-3/Task12/test_rbac.py -v

```

### 4. Run Static Application Security Testing — Semgrep & Bandit (Task 12)

```
semgrep scan --config auto phase-3/Task12/Task12_app.py
bandit -r phase-3/Task12/Task12_app.py

```

### 5. Run the Tamper-Evident Audit Logging Verification Script (Task 13)

```
python3 phase-3/Task13/Task13_audit_demo.py

```

### 6. Test Custom Wazuh SIEM Decoders and Rules (Task 14)

Copy `phase-3/Task14/local_decoder.xml` and `phase-3/Task14/local_rules.xml` into your Wazuh manager container and verify log parsing with `wazuh-logtest`:

```
sudo docker exec -it wazuh.manager /var/ossec/bin/wazuh-logtest

```