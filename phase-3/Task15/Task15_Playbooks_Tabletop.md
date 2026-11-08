# Aegis-Shield Incident Response Plan (Task 15)

## Playbook 1: Payroll Data Breach
- **Severity:** Critical
- **Trigger:** Wazuh Rule 100002 (`EXPORT_FULL_PAYROLL`) triggered via `payroll_audit_events.csv`.
- **Owner:** Lead SOC Analyst / Incident Commander
- **Backup Owner:** IT Systems Administrator

### Response Steps (The First 30 Minutes)
1. **Detect & Confirm (Minutes 0–5):** Verify the SIEM alert in the Wazuh dashboard. Check `payroll_audit_events.csv` to confirm user identity (`varsha.jadhav`), source IP, timestamp (`2026-09-24 02:10`), and volume of records exported.
2. **Immediate Containment (Minutes 5–15):** Revoke the compromised user session and temporarily disable the account in Active Directory / IAM (`passwd -l varsha.jadhav` or equivalent IAM suspension). Isolate the affected host from the internal network if endpoint compromise is suspected.
3. **Evidence Preservation (Minutes 15–20):** Capture RAM dump (if live host), export Wazuh JSON alert logs, and secure the exact CSV log line and web server access logs to maintain chain of custody.
4. **Stakeholder Notification (Minutes 20–30):** Brief the Information Security Manager and Legal Counsel. Notify HR leadership that employee PII export has been detected and contained.

- **Decision Points:** If the export destination is an external IP address, escalate immediately to a Tier-3 Data Exfiltration incident. If internal local storage, proceed to internal forensic triage.
- **Tabletop Questions (5 Hard Questions):**
  1. What exact database tables and employee fields were exposed in the export?
  2. Did the user credentials belong to an active employee or a dormant/stolen account?
  3. How long did the query take to execute, and was it throttled by the database firewall?
  4. Is there evidence that the exported file was transferred outside the corporate perimeter?
  5. What is our legal obligation regarding employee notification under regional data protection laws?

---

## Playbook 2: Ransomware Infection
- **Severity:** Critical
- **Trigger:** Multiple behavioral indicators including anomalous mass file modifications, shadow copy deletions, or high-severity endpoint security alerts.
- **Owner:** Infrastructure Security Lead
- **Backup Owner:** Incident Response Commander

### Response Steps (The First 30 Minutes)
1. **Detect & Confirm (Minutes 0–5):** Triage incoming endpoint alerts or sudden file-system rename activities. Verify if encryption extensions or ransom notes (`README.txt`) are present on shared network drives.
2. **Immediate Containment (Minutes 5–15):** **Network Disconnect:** Immediately sever network cables or disable Wi-Fi/VLAN interfaces on infected endpoints to halt lateral spread. Do not power off the machine (preserve RAM artifacts).
3. **Evidence Preservation (Minutes 15–20):** Collect volatile memory, system event logs, and a sample encrypted file along with the ransom note for decryption analysis.
4. **Stakeholder Notification (Minutes 20–30):** Alert Executive Management, the Chief Information Security Officer (CISO), and IT Infrastructure teams.

- **Decision Points:** If critical domain controllers are infected, activate total network blackout. If isolated to a single workstation, proceed with surgical host isolation.
- **Tabletop Questions (5 Hard Questions):**
  1. Which initial vector allowed the ransomware execution (phishing, RDP brute-force, or unpatched vulnerability)?
  2. Are our offline, immutable backups verified and accessible for recovery?
  3. What is our estimated Recovery Time Objective (RTO) and Recovery Point Objective (RPO)?
  4. Have attackers gained domain admin privileges or deployed lateral movement tools (e.g., PsExec, Cobalt Strike)?
  5. What communication channel will internal teams use if corporate email/chat systems are compromised?

---

## Playbook 3: Insider Salary Leak & Unauthorized Modification
- **Severity:** High
- **Trigger:** Wazuh Rule 100003 (`UPDATE_SALARY`) or anomalous after-hours record lookups (`payroll_audit_events.csv`).
- **Owner:** Senior Security Analyst
- **Backup Owner:** Internal Audit & HR Compliance Lead

### Response Steps (The First 30 Minutes)
1. **Detect & Confirm (Minutes 0–5):** Review Wazuh alert 100003 and cross-reference the audit trail (`siddharth.sharma`) against authorized change-management tickets and approval logs.
2. **Immediate Containment (Minutes 5–15):** Suspend database write access for the compromised account. Revert unauthorized salary table modifications using database transaction rollbacks or verified backups.
3. **Evidence Preservation (Minutes 15–20):** Export database query logs, application logs, and exact audit records showing before-and-after salary figures.
4. **Stakeholder Notification (Minutes 20–30):** Notify HR Director, Legal, and internal HRIS database administrators of unauthorized data tampering.

- **Decision Points:** If payroll has already been disbursed with incorrect figures, coordinate with finance for emergency payroll reversals. If caught prior to payroll processing, apply immediate database corrections.
- **Tabletop Questions (5 Hard Questions):**
  1. Did the insider bypass separation-of-duties controls or exploit a stolen supervisory credential?
  2. How many employee salary records were altered before detection?
  3. Is there a secondary audit log that confirms whether the modified data was viewed or exported?
  4. Does the employee have a documented disciplinary history or recent grievance?
  5. What logging enhancements are needed to prevent direct database modifications without multi-party approval?

---

## Tabletop Exercise & Gaps Report
- **Scenario Simulated:** Insider payroll data breach combined with off-hours database record tampering.
- **Gaps Identified & Improvements Made:**
  1. **Gap 1:** The initial contact tree lacked an on-call legal representative for night shifts. **Improvement:** Updated contact matrices with 24/7 rotating legal counsel.
  2. **Gap 2:** Evidence collection scripts required manual execution, delaying preservation. **Improvement:** Standardized automated forensic collection commands into a pre-configured shell script (`incident_grab.sh`).
  3. **Gap 3:** Ambiguity around customer/employee notification timelines under local regulations. **Improvement:** Established a formal governance decision rule.

## The "Think for Yourself" Governance Rule: Customer Notification Policy
> **Rule:** Who decides whether to tell customers or employees about a breach?
> The decision to notify external stakeholders must be authorized jointly by the Chief Executive Officer (CEO), Legal Counsel, and CISO, and must be executed within 48 hours of confirming that sensitive personal identifiable information (PII) or financial records have been exfiltrated or accessed by an unauthorized third party, or as strictly mandated by statutory compliance timelines.

## Expected Completion Checklist
- [x] Three complete playbooks written and linked to Task 14 detections.
- [x] First 30-minute action steps, communication protocols, and evidence preservation defined.
- [x] Tabletop exercise conducted, identifying 3 key gaps and implementing playbook improvements.
- [x] "Think for Yourself" customer notification rule established.
