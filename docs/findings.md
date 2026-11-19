# Vulnerability Findings

> **Sanitization Notice:** All findings below are from an isolated, offline training lab (`127.0.0.1`). Live exploit URLs and weaponized attack payloads have been intentionally omitted.

## Summary of Key Findings

| ID | Finding | Severity | Remediation Implemented | Status |
| :--- | :--- | :--- | :--- | :--- |
| F-01 | **SQL Injection (Auth Bypass)** on administrative login | High | Enforced parameterized SQL queries / ORM binding | Open (Tracked) |
| F-02 | **Hardcoded Secrets** detected in source code | High | Remediated and enforced via Semgrep SAST scans | Closed |
| F-03 | **Active Leavers (IAM)** retaining access post-offboarding | High | Automated IAM offboarding audit script & revocation workflow | Open (Tracked) |
| F-04 | **Missing JWT Signature Validation** on API Gateway | High | Enforced strict cryptographic signature verification middleware | Open (Tracked) |
| F-05 | **Cleartext PII & Payroll Storage** at rest | High | Implemented Fernet AES encryption (`data_protection.py`) | Closed |
| F-06 | **Broken Access Control** allowing direct admin page access | High | Replaced UI hiding with server-side RBAC + Pytest RBAC suite | Open (Tracked) |
| F-07 | **DOM XSS** in search bar | Medium | Enforced strict contextual output encoding and input sanitization | Open (Tracked) |
| F-08 | **Insecure Deserialization** via Python `pickle` | Medium | Detected via Bandit SAST and replaced with safe JSON parsing | Closed |
| F-09 | **CORS Wildcard (`*`)** misconfiguration | Medium | Restricted `Access-Control-Allow-Origin` to trusted allowlist | Open (Tracked) |

## DevSecOps Verification
- **SAST:** Semgrep and Bandit integrated to catch hardcoded credentials and unsafe deserialization before merge.
- **Automated Access Tests:** Pytest RBAC test suite validates role boundaries against privilege escalation.
