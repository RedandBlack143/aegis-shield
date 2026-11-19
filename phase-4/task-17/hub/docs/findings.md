# Vulnerability Findings

> **Sanitization Notice:** All findings below are from an isolated, offline training lab (`127.0.0.1`). Live exploit URLs and weaponized attack payloads have been intentionally omitted.

## Summary of Key Findings

| ID | Title | Severity | Status | Evidence |
| :--- | :--- | :--- | :--- | :--- |
| F-01 | **SQL Injection (Auth Bypass)** on administrative login | High | Open (Tracked) | [Lab finding proof](assets/Task11_SQLi_Auth_Bypass.png) |
| F-02 | **Hardcoded Secrets & Weak Crypto (MD5)** in source code | High | **Fixed & Verified** | [Semgrep Before](assets/fix4_semgrep_before.png) · [Semgrep After (0 findings)](assets/fix4_semgrep_after.png) |
| F-03 | **Active Leavers, Dormant & Unprotected Admin Accounts (IAM)** | High | **Fixed & Verified** | [IAM Before (17 violations)](assets/fix3_iam_before.png) · [IAM After (0 violations)](assets/fix3_iam_after.png) |
| F-04 | **Missing Login Rate Limiting (Brute Force)** | High | **Fixed & Verified** | [Rate Limit Before](assets/fix1_fix2_before.png) · [Rate Limit After (`HTTP 429`)](assets/fix1_fix2_after.png) |
| F-05 | **Cleartext PII & Payroll Storage** at rest | High | **Fixed & Verified** | [Fernet AES encryption proof](assets/Task8_Encryption_Demo.png) |
| F-06 | **Broken Access Control / IDOR** on payroll endpoint | High | **Fixed & Verified** | [Pytest Before (2 failed)](assets/fix5_rbac_before.png) · [Pytest After (4 passed)](assets/fix5_rbac_after.png) |
| F-07 | **DOM XSS / Raw HTML Injection** in search | Medium | **Fixed & Verified** | [Semgrep Before](assets/fix4_semgrep_before.png) · [Semgrep After](assets/fix4_semgrep_after.png) |
| F-08 | **Insecure Deserialization** via Python `pickle` | Medium | **Fixed & Verified** | Replaced with `json.loads` · [Semgrep After](assets/fix4_semgrep_after.png) |
| F-09 | **Missing Security Headers** (CSP, HSTS, X-Frame-Options) | Medium | **Fixed & Verified** | [Headers Before](assets/fix1_fix2_before.png) · [Headers After](assets/fix1_fix2_after.png) |

## DevSecOps Verification

- **SAST:** Semgrep and Bandit integrated to catch hardcoded credentials, weak hashing, raw HTML injection, and unsafe deserialization before merge.
- **Automated Access Tests:** Pytest RBAC test suite validates `401 Unauthorized` and `403 Forbidden` boundaries against IDOR and privilege escalation.
- **Edge Hardening:** Local Nginx reverse proxy enforces OWASP security headers and `5r/m` login rate limiting (`HTTP 429`).
