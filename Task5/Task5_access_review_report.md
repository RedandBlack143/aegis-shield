### Aegis-Shield Phase 1: Access Review Report

| User ID | Rule(s) Broken | Evidence | Risk Rating | Recommended Action |
| :--- | :--- | :--- | :--- | :--- |
| **U-0116** | Leaver Still Active | Status: Resigned (Exit 2026-06-03) | High | Disable account immediately |
| **U-0152** | Leaver Still Active | Status: Resigned (Exit 2026-07-29) | High | Disable account immediately |
| **U-0565** | Leaver Still Active | Status: Resigned (Exit 2026-04-08) | High | Disable account immediately |
| **U-0583** | Leaver Still Active | Status: Resigned (Exit 2026-07-31) | High | Disable account immediately |
| **U-0598** | Leaver Still Active | Status: Resigned (Exit 2026-04-06) | High | Disable account immediately |
| **U-0630** | Leaver Still Active | Status: Resigned (Exit 2026-06-19) | High | Disable account immediately |
| **U-0332** | Dormant Account | Last Login: 2026-03-11 (>90 days old) | Medium | Review with manager; disable if no longer required |
| **U-0420** | Dormant Account | Last Login: 2026-03-03 (>90 days old) | Medium | Review with manager; disable if no longer required |
| **U-0428** | Dormant Account | Last Login: 2026-03-13 (>90 days old) | Medium | Review with manager; disable if no longer required |
| **U-0484** | Dormant Account | Last Login: 2026-03-05 (>90 days old) | Medium | Review with manager; disable if no longer required |
| **U-0615** | Dormant Account | Last Login: 2026-03-02 (>90 days old) | Medium | Review with manager; disable if no longer required |
| **U-9001** | Shared Account | Name: (shared account), Emp ID: Blank | High | Identify owner; replace with service account/API key or disable |
| **U-0099** | ADMIN_NO_MFA | Genuine admin with MFA switched off | Critical | Enforce MFA immediately |
| **U-0267** | Admin Without MFA & Role Creep | Role: ADMIN (Support), MFA: N | Critical | Enforce MFA immediately or revoke Admin privileges |
| **U-0554** | Admin Without MFA & Role Creep | Role: ADMIN (Support), MFA: N | Critical | Enforce MFA immediately or revoke Admin privileges |
| **U-0597** | Admin Without MFA & Role Creep | Role: ADMIN (Support), MFA: N | Critical | Enforce MFA immediately or revoke Admin privileges |
| **U-9002** | Shared Account, No MFA & Role Creep | Name: (shared account), Role: ADMIN, MFA: N | Critical | Identify owner; replace with service account/API key or disable |

### Missed Items & Validation Notes

*   **Over-flagged Role Creep:** U-0107 (Human Resources) was previously flagged as a Role Creep violation. The vault omits this user, indicating that HR is considered a legitimate Admin owner in this environment.
*   **Classification Nuance (Genuine Admin):** The vault labels U-0099 (Finance & Accounts) strictly as `ADMIN_NO_MFA`, noting it is a "Genuine admin with MFA switched off." I initially flagged U-0099 for Role Creep by interpreting the 'IT and security owners only' rule too strictly without accounting for departmental system owners.
*   **Violation Priority:** The vault classifies U-9002 exclusively as a `SHARED_ACCOUNT`. While this account also violated MFA and Role rules, the root cause (a generic account with no accountability) supersedes the other violations.
*   **Incident Escalation:** The vault explicitly notes that the 6 active leaver accounts were actually used after exit. This detail elevates the finding from a simple administrative oversight to an active security incident.
