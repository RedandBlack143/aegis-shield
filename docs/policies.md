# Security Policies & Incident Response

## Governance & Data Protection Policies
- **Data Classification & Encryption:** Sensitive PII and payroll records must be encrypted at rest using approved symmetric encryption (Fernet/AES) and never stored in cleartext.
- **Identity & Access Management (IAM):** Least-privilege RBAC is enforced server-side. Terminated employee accounts must be revoked immediately upon HR offboarding, and administrative accounts require Multi-Factor Authentication (MFA) plus strong password complexity rules.
- **Secure Development:** All code commits undergo static analysis (Semgrep/Bandit), parameterized queries are mandatory for database operations, and secrets must never be hardcoded in repositories.
- **Lab Isolation Policy:** Vulnerable test environments (OWASP Juice Shop, DVWA) must remain bound strictly to `127.0.0.1` and never be exposed to public or LAN interfaces.

## Incident Response (IR) Playbooks
- **Containment SLA:** Critical security alerts (such as mass payroll data exfiltration or unauthorized admin access) carry a **30-minute containment SLA**.
- **Escalation & Breach Notification:** Confirmed security incidents involving sensitive personal data follow formal escalation procedures aligned with ISO 27001 (A.16) and India's DPDP Act 2023 breach notification principles.
- **Evidence Preservation:** Tamper-evident audit logs are preserved before system remediation to support root-cause analysis.
