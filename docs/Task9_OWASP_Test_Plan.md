# OWASP Top 10 Assessment Plan & Results

## 1. Top 10 Explanations
* **A01 Broken Access Control:** Users can access data or perform actions they aren't permitted to.
* **A02 Cryptographic Failures:** Sensitive data is stored or transmitted without proper encryption.
* **A03 Injection:** Untrusted user input tricks the application into executing unintended commands (e.g., SQL).
* **A04 Insecure Design:** Flaws in the core business logic or architecture.
* **A05 Security Misconfiguration:** Insecure default settings or excessively detailed error messages.
* **A06 Vulnerable and Outdated Components:** Using third-party libraries with known security holes.
* **A07 Identification and Auth Failures:** Weak session management or easily bypassable logins.
* **A08 Software and Data Integrity Failures:** Failing to verify the integrity of updates, data, or tokens (e.g., JWT).
* **A09 Security Logging and Monitoring Failures:** Failing to log critical security events.
* **A10 Server-Side Request Forgery (SSRF):** The server fetches a remote resource without validating the URL.

## 2 & 4. Test Plan & Results Table

| OWASP Category | Test in Juice Shop | Expected Safe Result | Actual Result / Reason |
| :--- | :--- | :--- | :--- |
| **A01 Access Control** | Navigate to `/#/administration` without admin rights. | 403 Forbidden | **Found:** Page loads; users can view/delete feedback. |
| **A02 Crypto Failures** | Inspect network traffic for FTP file downloads. | Data encrypted / HTTPS | **Found:** Sensitive documents exposed over HTTP. |
| **A03 Injection** | Enter `' OR 1=1--` in the email login field. | Invalid credentials | **Found:** Bypassed authentication as the admin user. |
| **A04 Insecure Design** | Change cart item quantity to `-10`. | Input validation error | **Found:** Order processes and subtracts from total price. |
| **A05 Misconfiguration** | Trigger a forced 500 server error via API. | Generic error page | **Found:** Revealed verbose stack traces showing file paths. |
| **A06 Vuln Components** | Upload an XML payload (XXE) to the B2B endpoint. | XML safely parsed | **Found:** Extracted `/etc/passwd` via outdated XML parser. |
| **A07 Auth Failures** | Use Burp Intruder to brute-force a user's pin. | Account lockout | **Found:** No rate limiting; successfully brute-forced. |
| **A08 Integrity Failures** | Manipulate JWT signature algorithm to `None`. | Token rejected | **Found:** Forged token accepted, granting admin access. |
| **A09 Logging/Monitor** | Check logs for failed admin login attempts. | Alerts generated | **Not Tested:** Lab environment lacks a centralized SIEM. |
| **A10 SSRF** | Submit a localhost URL to the profile image fetcher. | URL rejected | **Not Tested:** Out of scope for this manual assessment phase. |
