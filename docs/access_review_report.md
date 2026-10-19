# IAM & Access Review Report (Task 5)
**Review Date:** 30 Sep 2026

## Executive Summary
An automated audit of the `users_review` database against the Aegis Shield Policy Pack revealed significant violations: 6 active leavers, 5 dormant accounts, 2 undocumented shared accounts, and widespread Privilege Creep (non-IT staff holding ADMIN roles without MFA).

## 1. Active Leavers (Critical Risk)
*Rule Broken: Terminated employee accounts must be disabled within 24 hours of their exit date.*
* **kalpana.gowda** (Left 2026-06-03, but is_active=Y)
* **deepak.ansari** (Left 2026-07-29, but is_active=Y)
* **vivek.mukherjee2** (Left 2026-04-08, but is_active=Y)
* **hari.sundaram** (Left 2026-07-31, but is_active=Y)
* **anjali.das** (Left 2026-04-06, but is_active=Y)
* **lavanya.subramanian** (Left 2026-06-19, but is_active=Y)
**Action:** Disable immediately. 

## 2. Shared / Generic Accounts (High Risk)
*Rule Broken: Accounts must be provisioned individually; no shared accounts.*
* **payroll.shared@znova-demo.example**
* **admin.backup@znova-demo.example**
**Action:** Disable these accounts. Provision individual named accounts for the payroll team and backup administrators.

## 3. Admins Without MFA & Privilege Creep (High Risk)
*Rule Broken: Admin role is for IT/Security only; Admins must use MFA.*
* **sanjay.kumar** (Role is ADMIN but works in Finance & Accounts. MFA=N)
* **vijay.ramesh** (Role is ADMIN but works in Human Resources)
* **rajesh.patel** (Role is ADMIN but works in Customer Support. MFA=N)
* **girish.kamath** (Role is ADMIN but works in Customer Support. MFA=N)
* **ekta.murthy** (Role is ADMIN but works in Customer Support. MFA=N)
**Action:** Revoke the ADMIN role from these business users immediately and enforce MFA on the remaining IT administrators.

## 4. Dormant Accounts (Medium Risk)
*Rule Broken: Accounts unused for 90 days must be reviewed.*
* **aishwarya.dsouza** (Last login 2026-03-11)
* **kabir.saxena** (Last login 2026-03-03)
* **dhruv.george** (Last login 2026-03-13)
* **omkar.kapoor** (Last login 2026-03-05)
* **karthik.naik** (Last login 2026-03-02)
**Action:** Contact their respective managers. Suspend accounts if no longer required.

---

### The "Think for yourself" Question
**Should a person who left the company have their account disabled the same day? What if their manager needs the files?**
Yes, the account must be disabled (authentication blocked) on the exact day of termination to prevent insider threats. If a manager needs access to their files, IT should transfer data ownership or grant the manager delegated access to the disabled user's OneDrive/mailbox, rather than leaving the former employee's login credentials active.
