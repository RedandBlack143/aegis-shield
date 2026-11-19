# Vulnerability Findings

> **Sanitization Notice:** All findings below are from an isolated, offline training lab (`127.0.0.1`). Live exploit URLs and weaponized attack payloads have been intentionally omitted.

## Summary of Key Findings

| ID | Title | Severity | Status | Evidence |
| :--- | :--- | :--- | :--- | :--- |
| F-01 | **SQL Injection (Auth Bypass)** on administrative login | High | Open (Tracked) | [Lab finding proof](assets/Task11_SQLi_Auth_Bypass.png) |
| F-02 | **Hardcoded Secrets** detected in source code | High | Fixed | Remediated & verified via Semgrep SAST |
| F-03 | **Active Leavers (IAM)** retaining access post-offboarding | High | Open (Tracked) | IAM offboarding audit report |
| F-04 | **Missing JWT Signature Validation** on API Gateway | High | Open (Tracked) | Local API verification (retest Task 18) |
| F-05 | **Cleartext PII & Payroll Storage** at rest | High | Fixed | [Fernet AES encryption proof](assets/Task8_Encryption_Demo.png) |
| F-06 | **Broken Access Control** allowing direct admin page access | High | Open (Tracked) | [Admin BAC proof](assets/Task11_BAC_Admin.png) · [Pytest RBAC suite](assets/Task6_AS-06_Pytest_Results.png) |
| F-07 | **DOM XSS** in search bar | Medium | Open (Tracked) | [DOM XSS proof](assets/Task11_XSS_Search.png) |
| F-08 | **Insecure Deserialization** via Python `pickle` | Medium | Fixed | Bandit SAST pass (replaced with JSON) |
| F-09 | **CORS Wildcard (`*`)** misconfiguration | Medium | Open (Tracked) | HTTP header check (retest Task 18) |

## DevSecOps Verification

- **SAST:** Semgrep and Bandit integrated to catch hardcoded credentials and unsafe deserialization before merge.
- **Automated Access Tests:** Pytest RBAC test suite validates role boundaries against privilege escalation.
