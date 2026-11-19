# Detections & Monitoring

> **Architecture Note:** Because hosting a live SIEM stack publicly is unnecessary and resource-intensive, the Wazuh SIEM and vulnerable lab run strictly offline in a private local VM (`127.0.0.1`). This Hub publishes sanitized detection logic and static evidence.

## 1. Tamper-Evident Audit Logging

- **Control:** SHA-256 hash-chained audit logs for the financial/payroll database.
- **Purpose:** Prevents silent tampering of payroll records—any modification or deletion of historical entries breaks the cryptographic hash chain and triggers an integrity alert.

## 2. Wazuh SIEM Detection Rules

- **Rule `100002` — Mass Payroll Data Exfiltration:** Monitors database access logs for abnormal bulk export volumes and triggers high-priority SOC alerts.
- **Coverage:** Validated against simulated attack scenarios in the isolated lab environment to verify alerting and triage workflows.

## 3. Verification Evidence

### Wazuh SIEM Dashboard
![Wazuh SIEM Dashboard](assets/Task14_Dashboard.png)

### Isolated Lab Network Proof (`127.0.0.1`)
![Lab Isolation Proof](assets/Task4_isolation_proof.jpg)

### System Architecture Data-Flow Diagram
![Architecture DFD](assets/Task2_Architecture_DFD.png)
