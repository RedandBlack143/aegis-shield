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
