# Remediation & Retest Verification (Task 18)

All five prioritized security fixes were implemented in the isolated local environment (`127.0.0.1`) and verified with **Before** and **After** evidence.

---

## Fix #1 & Fix #2: Security Headers & Login Rate Limiting (Nginx Proxy)

- **Remediation:** Deployed a hardened local Nginx reverse proxy (`127.0.0.1:8080`) with `server_tokens off`, OWASP security headers (`X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `HSTS`, `CSP`), and `limit_req` (`5r/m`, `burst=3`, `429`) on `/rest/user/login`.
- **Retest Result:** All 5 security headers present; requests 05–10 blocked with `HTTP 429 Too Many Requests`.

**Before:**
![Fix 1 & 2 Before](assets/fix1_fix2_before.png)

**After:**
![Fix 1 & 2 After](assets/fix1_fix2_after.png)

---

## Fix #3: IAM Access Review Remediation (Active Leavers, Dormant & Admin MFA)

- **Remediation:** Disabled 6 active leaver accounts, 5 dormant accounts (>90 days), and 2 shared accounts; enforced MFA on `U-0099`; revoked Admin role creep on `U-0267`, `U-0554`, and `U-0597`.
- **Retest Result:** `iam_audit.py` dropped from **17 violations** to **`Total Violations Found: 0`**.

**Before:**
![Fix 3 IAM Before](assets/fix3_iam_before.png)

**After:**
![Fix 3 IAM After](assets/fix3_iam_after.png)

---

## Fix #4: Secure Code Patching (Semgrep SAST)

- **Remediation:** Patched `app_before.py` → `app_after.py` by removing hardcoded secrets, replacing `MD5` with `werkzeug.security.generate_password_hash`, replacing `render_template_string` with `jsonify`, replacing `pickle.loads` with `json.loads`, and binding Flask strictly to `127.0.0.1`.
- **Retest Result:** Semgrep dropped from **4 blocking findings** to **`0 findings`** across 187 rules.

**Before:**
![Fix 4 Semgrep Before](assets/fix4_semgrep_before.png)

**After:**
![Fix 4 Semgrep After](assets/fix4_semgrep_after.png)

---

## Fix #5: Broken Access Control / IDOR Enforcement (Pytest RBAC)

- **Remediation:** Added server-side authentication (`401`) and ownership/role authorization (`403`) checks to `/salary/<int:emp_id>`.
- **Retest Result:** `pytest -v test_rbac_fix5.py` went from **2 failed, 2 passed** to **`4 passed in 0.07s`**.

**Before:**
![Fix 5 RBAC Before](assets/fix5_rbac_before.png)

**After:**
![Fix 5 RBAC After](assets/fix5_rbac_after.png)

---

## Regression Checklist

Run these checks before every release to prevent regressions:

- [x] **Headers Check:** `curl -sI http://127.0.0.1:8080` returns `CSP`, `HSTS`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, and `Referrer-Policy`.
- [x] **Rate Limit Check:** 10 rapid `POST /rest/user/login` requests trigger `HTTP 429` after the burst threshold.
- [x] **IAM Hygiene Check:** `python3 iam_audit.py iam_users_after.csv` returns `Total Violations Found: 0`.
- [x] **SAST Gate:** `semgrep --config p/python --config p/secrets --metrics=off app_after.py` returns `0 findings`.
- [x] **RBAC / IDOR Gate:** `APP_MODULE=app_after pytest -v test_rbac_fix5.py` passes `4/4` tests (`401` unauthenticated, `403` cross-user IDOR, `200` owner/admin).

## Remaining Risks & Next Steps

- **F-01 (Lab SQLi Auth Bypass):** Remains open in the upstream training lab container; mitigated in production architecture via parameterized queries (already enforced in `app_after.py`).
- **Automated Offboarding:** IAM remediation was executed via script; production should integrate HRIS webhooks to auto-disable accounts on exit date.
