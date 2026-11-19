# Phase 4 - Task 16: Risk Register Summary & Compliance Mapping
**Candidate:** Prem Kumar N | **Track:** CyberSecurity

*Disclaimer: The compliance mappings and risk evaluations in this document are for educational and learning purposes only. They do not constitute professional legal or regulatory advice.*

## 1. Risk Register

| Risk ID | Risk (what could go wrong) | Asset | Likelihood (1-5) | Impact (1-5) | Score | Rating | Existing controls | Treatment (mitigate/accept/transfer/avoid) | Owner | Due | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| R-01 | SQL Injection (SQLi) authentication bypass on administrative dashboard | Web Application (Juice Shop) | 5 | 5 | 25 | **High** | None (Backend fails to parameterize input) | Mitigate | Lead Developer | 2026-11-15 | Open |
| R-02 | Terminated employees (Active Leavers) retaining active IAM credentials | IAM System / Active Directory | 4 | 5 | 20 | **High** | Manual HR review process (failing) | Mitigate | IT Identity Admin | 2026-11-12 | Open |
| R-03 | Missing JWT Signature validation enabling identity spoofing | API Gateway | 4 | 5 | 20 | **High** | Basic token presence check only | Mitigate | Backend API Lead | 2026-11-18 | Open |
| R-04 | DOM XSS in Search Bar allowing session hijacking | Frontend UI | 4 | 3 | 12 | **Medium** | None (No output encoding) | Mitigate | Frontend Eng | 2026-11-14 | Open |
| R-05 | Broken Access Control (Standard user accessing admin pages directly) | Web Application Core | 4 | 4 | 16 | **High** | UI element hiding (Insufficient) | Mitigate | Security Architect | 2026-11-16 | Open |
| R-06 | Hardcoded AWS/API secrets embedded in public source code | GitHub Repository | 5 | 5 | 25 | **High** | Semgrep scans (Phase 3 control) | Mitigate | DevSecOps Lead | 2026-11-10 | Closed |
| R-07 | CORS Wildcard (*) misconfiguration leading to cross-origin data theft | API Server | 3 | 3 | 9 | **Medium** | Default web framework config | Mitigate | Backend API Lead | 2026-11-14 | Open |
| R-08 | Silent database tampering of payroll records (No audit trail) | Financial Database | 2 | 5 | 10 | **Medium** | Hash-chained logs (Phase 3 control) | Mitigate | Database Admin (DBA) | 2026-11-10 | Closed |
| R-09 | Insecure Deserialization via Python pickle objects | Python Backend Service | 2 | 5 | 10 | **Medium** | Bandit scans (Phase 3 control) | Mitigate | Backend Eng | 2026-11-10 | Closed |
| R-10 | Cleartext storage of highly sensitive PII and Payroll data at rest | Financial Database | 3 | 5 | 15 | **High** | Fernet encryption script (Phase 2) | Mitigate | Database Admin (DBA) | 2026-11-20 | Closed |
| R-11 | Intentional vulnerable test lab exposure to physical LAN network | Docker Host (Kali) | 2 | 4 | 8 | **Medium** | Localhost binding (127.0.0.1) in compose file | Mitigate | Security Tester | 2026-11-10 | Closed |
| R-12 | Lack of defined Incident Response SLAs leading to prolonged containment | Security Operations | 3 | 4 | 12 | **Medium** | New IR playbooks with 30 min SLA | Mitigate | CISO | 2026-11-10 | Closed |
| R-13 | Mass payroll data exfiltration occurs completely undetected | Financial Database | 3 | 5 | 15 | **High** | Wazuh SIEM Rule 100002 | Mitigate | SOC Analyst | 2026-11-10 | Closed |
| R-14 | Zombie services (Apache) conflicting with critical ports during deployment | Docker Host | 3 | 2 | 6 | **Low** | Systemctl disable applied | Accept | SysAdmin | 2026-11-10 | Closed |
| R-15 | Missing Multi-Factor Authentication (MFA) on Admin accounts | IAM System | 4 | 5 | 20 | **High** | Password complexity rules only | Mitigate | IT Identity Admin | 2026-11-25 | Open |

## 2. Compliance Mapping Table

| Control Implemented | ISO 27001 Theme | Privacy Principle (India DPDP 2023 / GDPR) |
| :--- | :--- | :--- |
| 1. Fernet AES Encryption (data_protection.py) | Cryptography (A.10) | Data Security & Confidentiality |
| 2. Pytest RBAC Unit Test Suite | Access Control (A.9) | Purpose Limitation & Data Minimization |
| 3. SHA-256 Hash-Chained Audit Logs | Logging & Monitoring (A.12.4) | Accountability & Integrity |
| 4. JWT Signature Validation Rules | System & App Access Control | Data Security |
| 5. Parameterized SQL Queries | Secure System Engineering (A.14) | Integrity & Confidentiality |
| 6. Semgrep SAST Scanning | Secure Development (A.14.2) | Security by Design |
| 7. Docker Network Isolation (127.0.0.1) | Network Security (A.13.1) | Data Security |
| 8. Wazuh SIEM Mass-Export Detection | Information Security Incident Mgmt (A.16) | Accountability & Breach Notification |
| 9. Offboarding IAM Script/Audit | Human Resource Security (A.7) | Storage Limitation / Right to Erasure |
| 10. CORS Policy Configuration | System Acquisition & Maintenance (A.14) | Data Confidentiality |
| 11. Incident Response Playbooks (30m SLA) | Incident Management (A.16.1) | Breach Notification |
| 12. Password Complexity Policies | User Authentication (A.9.2) | Data Security |

## 3. Top 5 Business Risks (Executive Summary)

**1. Hardcoded AWS/API secrets embedded in public source code (Score: 25 - High)**
* *What would change the rating:* Implementing automated pre-commit hooks (like `detect-secrets` or GitHooks) to prevent developers from committing secrets in the first place would reduce the likelihood from 5 to 1.

**2. SQL Injection (SQLi) authentication bypass on administrative dashboard (Score: 25 - High)**
* *What would change the rating:* Enforcing strict Object-Relational Mapping (ORM) and parameterized queries framework-wide would eliminate the vulnerability, dropping the likelihood to 1.

**3. Terminated employees (Active Leavers) retaining active IAM credentials (Score: 20 - High)**
* *What would change the rating:* Integrating the HR offboarding system directly with Active Directory for automated, zero-touch credential revocation would reduce the likelihood from 4 to 1.

**4. Missing Multi-Factor Authentication (MFA) on Admin accounts (Score: 20 - High)**
* *What would change the rating:* Enforcing hardware-based MFA (e.g., FIDO2/YubiKey) or TOTP for all administrative access would drastically reduce the likelihood of credential stuffing/phishing success from 4 to 1.

**5. Missing JWT Signature validation enabling identity spoofing (Score: 20 - High)**
* *What would change the rating:* Updating the API gateway middleware to strictly require and validate cryptographic signatures on all tokens would drop the likelihood of spoofing to 1.

## 4. Think For Yourself: Tie-Breaker Strategy
**Question:** *Two risks have the same score. How do you decide which to treat first?*

**Answer:** When two risks share the exact same numeric score (e.g., both are a 20), I prioritize them based on **Impact**. A risk with a Likelihood of 4 and Impact of 5 (Score 20) is treated *before* a risk with a Likelihood of 5 and Impact of 4 (Score 20). If the impacts are also identical, the tie is broken by evaluating **Compliance/Regulatory Fines** (e.g., a data breach violating India's DPDP Act takes precedence) and **Velocity** (how fast the risk could materialize into a business disruption).
