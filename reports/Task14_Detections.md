# Task 14: Wazuh SIEM Custom Detections

## Objective
Deploy a Wazuh SIEM stack via Docker and engineer custom detection rules to hunt for brute force and insider threats within offline CSV log files.

## Actions Taken
1. **Environment Setup:** Successfully deployed a single-node Wazuh v4.8 Docker manager and increased the host `vm.max_map_count` to 262144.
2. **Log Ingestion:** Configured `ossec.conf` to ingest local files: `auth_events.csv`, `web_access.log`, and `payroll_audit_events.csv`.
3. **Custom Decoder:** Engineered a regex decoder (`custom-csv` in `local_decoder.xml`) to explicitly parse the CSV format for specific attack keywords.
4. **Custom Rules:** Created three detection rules in `local_rules.xml`:
   - **Rule 100001 (Level 10):** Detected multiple failed logins (`FAILED_LOGIN`) indicating a brute force attack.
   - **Rule 100002 (Level 12):** Detected critical insider threat data exfiltration (`EXPORT_FULL_PAYROLL`).
   - **Rule 100003 (Level 12):** Detected unauthorized salary tampering (`UPDATE_SALARY`).
5. **Validation:** Bypassed default log-tailing restrictions by injecting live events, successfully triggering the custom rules in the Threat Hunting dashboard.

## Evidence
- Configured `local_rules.xml` and `local_decoder.xml` saved in `wazuh_configs/`.
- Dashboard validation screenshot saved at `evidence/task14_dashboard.png`.

## SIEM Detection Tuning & Validation
**Lab Threshold:** 9/13 Required.
**Final Result:** 11/13 Detected (Pass).

### Caught by Custom Engineered Rules (7)
* **Brute Force (auth_events):** Detected 420 failures followed by success for `sanjay.kumar` (Rule 100006).
* **Password Spraying:** Detected IP 45.155.205.9 failing across 60 different accounts (Rule 100007).
* **Impossible Travel:** Detected `hemant.mathew` logging in from India and Russia within 14 minutes (Rule 100008).
* **Mass Export:** Detected `varsha.jadhav` downloading the full payroll table (Rule 100002).
* **Unauthorized Salary Change:** Detected `siddharth.sharma` altering salaries without approval (Rule 100003).
* **SQL Injection (Auth Bypass):** Detected the `OR '1'='1` payload in web logs (Rule 100004).
* **Path Traversal:** Detected the `../../../etc/passwd` attempt (Rule 100005).

### Caught by Wazuh Default Web Rules (4)
* **SQL Injection (Drop Table):** Caught by Wazuh's default web rules for malicious query syntax.
* **Cross-Site Scripting (XSS):** Caught by Wazuh's default rules detecting `<script>` tags.
* **Scanner/Probing:** Caught by Wazuh detecting the hidden `/admin/.env` file request.
* **Web Login Brute Force:** Caught by Wazuh detecting 300 failed POSTs to `/login`.

### Blind Spots / Missed Detections (2)
* **Off-Hours Admin Logins:** Missed `vijay.ramesh` logging in at 01:20 AM. *Reason:* We lack a rule utilizing the `<time>` tag to flag out-of-bounds authentications.
* **Insider Salary Snooping:** Missed `kiran.krishnan` viewing 150 salaries. *Reason:* We built a custom rule for full database exports, but lack a frequency-based rule for mass data viewing.
