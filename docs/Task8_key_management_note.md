# Cryptography and Key Management Note
**Project:** Aegis-Shield (WorkforceOS)

## 5. Key Management Policy
Encryption is useless if the key is easily accessible. For Aura Workforce, the encryption keys for sensitive fields (Salary, Bank Account) must be strictly managed:
* **Where the key lives:** Keys will never be hardcoded in the application source code or stored in the same database as the encrypted data. In production, keys must be managed by a dedicated, secure Hardware Security Module (HSM) or a managed cloud service like AWS KMS (Key Management Service) or HashiCorp Vault.
* **Who can use it:** No human should have direct access to read the plaintext key. Only the specific WorkforceOS backend service role (via IAM permissions) is authorized to request cryptographic operations from the Key Management Service.
* **How it is rotated:** Keys will be subject to automated rotation every 90 days. The KMS will retain older keys to decrypt historical data, but all new data will automatically be encrypted using the newest generated key (Envelope Encryption). 

## 6. The Limits of Encryption at Rest
Encryption at rest protects sensitive data against the physical theft of hard drives or the unauthorized downloading of raw database backup files. However, it **does not** protect against application-level vulnerabilities like SQL Injection (SQLi), Cross-Site Scripting (XSS), or compromised administrator accounts. If an attacker tricks the application into querying the data, the application will helpfully decrypt the data using its authorized key and hand it directly to the attacker.
