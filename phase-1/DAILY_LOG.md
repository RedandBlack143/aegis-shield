# Daily Log
Copy one block per working day.

**Date:** October 19, 2026
**Done today:** Initialized the Git repository for the Aegis-Shield project. Created the folder structure (`docs/`, `evidence/`) and added all standard project management and documentation templates.
**Doing next:** Task 2 (Setting up the vulnerable environment and threat modeling).
**Blocked by:** Getting a "Standard output is not a terminal" error when trying to bulk-create template files. Solved by creating them individually using the `nano` text editor.
**One thing I learned:** Proper repository structure and standardized templates are essential for maintaining a clean and professional cybersecurity project.

**Date:** October 20, 2026
**Done today:** Set up the local vulnerable environment using OWASP Juice Shop. Created STRIDE threat models for the WorkforceOS architecture using OWASP Threat Dragon to identify potential security boundaries.
**Doing next:** Task 3 (Application enumeration and mapping).
**Blocked by:** N/A
**One thing I learned:** Using the STRIDE methodology makes it much easier to systematically identify specific threats.

**Date:** October 21, 2026
**Done today:** Conducted initial enumeration and mapping of the vulnerable application. Identified key input fields, API endpoints, and potential attack surfaces.
**Doing next:** Task 4 (Testing for Injection vulnerabilities).
**Blocked by:** Mapping the hidden endpoints took longer than expected; had to carefully review proxy history to catch background API calls.
**One thing I learned:** Thorough reconnaissance is critical; missing a hidden endpoint means missing a potential vulnerability.

**Date:** October 22, 2026
**Done today:** Tested for and successfully identified SQL Injection and Cross-Site Scripting (XSS) vulnerabilities within the application. Captured evidence screenshots.
**Doing next:** Task 5 (Testing for Broken Access Control).
**Blocked by:** Kept getting generic errors during the SQL injection login bypass. Had to spend extra time figuring out how to properly balance the single quotes and comment out the rest of the query.
**One thing I learned:** Input validation and parameterized queries are absolutely mandatory for preventing injection attacks.

**Date:** October 23, 2026
**Done today:** Assessed the application for Broken Access Control and Insecure Direct Object References (IDOR). Accessed unauthorized user data.
**Doing next:** Task 6 (Documenting findings).
**Blocked by:** N/A
**One thing I learned:** Relying on hidden URLs or UI elements for security is ineffective against an attacker using an interception proxy.

**Date:** October 26, 2026
**Done today:** Drafted the formal vulnerability report using `finding_template.md`. Documented the CVSS scores, remediation steps, and attached evidence for the discovered flaws.
**Doing next:** Task 7 (Authentication testing).
**Blocked by:** Calculating the CVSS v3 score correctly; had to re-read the scoring guide to make sure the environmental metrics accurately reflected our specific Juice Shop setup.
**One thing I learned:** Clear documentation is just as important as finding the exploit, as it allows developers to actually fix the issue.

**Date:** October 27, 2026
**Done today:** Completed authentication vulnerability testing (login, registration, password reset, lockout, token expiry). Documented findings and committed to the `phase-2` tag.
**Doing next:** Task 8 (Data Protection).
**Blocked by:** Updating the Git tag. My new commits weren't showing up under `phase-2` on GitHub. Learned I had to use `git tag -f phase-2` locally and then force-push it with `git push -f origin phase-2`.
**One thing I learned:** Weak password policies and lack of rate limiting make brute-force and credential stuffing attacks trivial.

**Date:** October 28, 2026
**Done today:** Completed Task 8 (Data Protection). Wrote a Python script using the cryptography library to encrypt and mask sensitive employee data. Wrote a Key Management Note.
**Doing next:** Task 9 (Testing the application against common attack categories).
**Blocked by:** Basic terminal navigation. Got temporarily stuck in the `nano` editor trying to save the daily log, and then had to figure out the exact `mv` command syntax to properly rename my evidence screenshot and move it into the `evidence/` folder.
**One thing I learned:** Encryption at rest protects against physical theft of data, but it doesn't protect against application-layer attacks like SQL injection.

**Date:** October 29, 2026
**Done today:** Completed Task 9 (OWASP Top 10 assessment). Built a comprehensive test plan and recorded 8 findings mapped to Day 2 STRIDE models. Manually exploited Juice Shop to capture evidence, specifically bypassing the admin login using SQL Injection (`' OR 1=1--`) and accessing the restricted `/ftp` directory via forced browsing to expose sensitive documents like acquisitions.md.
**Doing next:** Task 10 (Comparing manual results with automated vulnerability scanners).
**Blocked by:** Getting JWT tokens to decode properly in Burp; had to install the JSON Web Tokens extension to cleanly modify the header to "Alg: None".
**One thing I learned:** Broken Access Control is often the easiest to exploit because it relies on human logic errors rather than complex code manipulation.

**Date:** October 30, 2026
**Done today:** Executed automated scanning using Nmap for port discovery and OWASP ZAP for active spidering and fuzzing against the Juice Shop target. Triaged the ZAP report findings, confirming True Positives like SQL Injection, Missing Anti-clickjacking Headers, and CORS misconfigurations, while suppressing false positives like Unix Timestamp disclosure.
**Doing next:** Task 11 (Manual Proof of Concepts).
**Blocked by:** Sifting through the large ZAP report to filter out the noise took careful manual review.
**One thing I learned:** Automated scanners are excellent for catching misconfigurations and low-hanging fruit, but human triage is mandatory to validate findings and eliminate false positives.

**Date:** November 2, 2026
**Done today:** Completed Task 11 by manually reproducing SQL Injection (Authentication Bypass), DOM XSS, and Broken Access Control vulnerabilities. Captured evidence screenshots and authored Task11_Prove_It.md with root causes, developer fixes, and business impacts. Committed and pushed all documentation to GitHub under the phase-3 tag.
**Doing next:** Task 12 (Finalizing Phase 3 Reporting).
**Blocked by:** Navigating directly to the BAC administration URL threw a 403 Forbidden error initially. Solved by authenticating as an admin via SQL injection first before forcing the route.
**One thing I learned:** Visual evidence is critical in VAPT reporting; capturing the payload and the server's response in a single screenshot provides undeniable proof for developers.

**Date:** November 3, 2026
**Done today:** Completed Task 12 (Secure Code Review). Bypassed Python environment restrictions to install Bandit and Semgrep. Scanned the payroll_portal repository and reviewed requirements.txt for outdated packages. Manually reviewed the code to identify all 11 planted vulnerabilities. Remediated three critical flaws in app.py (SQL Injection via parameterized queries, Path Traversal via secure_filename, and disabling Debug mode). Generated clean post-remediation scan evidence and committed the organized deliverables (src, docs, evidence) to the local Git repository.
**Doing next:** Task 13 (Application Audit Logging - designing logs that show who did what).
**Blocked by:** Encountered Kali Linux's "externally-managed-environment" error when trying to install Semgrep via pip. Solved by overriding the lock with the --break-system-packages flag. Also encountered a no such table: users database error when trying to run the app locally, realizing the lab was designed strictly for static analysis and manual remediation rather than live execution.
**One thing I learned:** Automated SAST tools like Bandit and Semgrep are excellent for finding hardcoded secrets and misconfigurations, but manual code review is absolutely essential for catching logical flaws like Broken Access Control and IDOR.

**Date:** November 4, 2026
**Done today:** Completed Task 13 (Audit Logging). Designed a tamper-evident database schema for payroll actions. Wrote a Python script (audit_demo.py) implementing cryptographic hash chaining (SHA-256) to link log entries. Simulated an insider threat altering database records and successfully detected the tampering. Drafted the logging specification (Task13_Logging_Spec.md) covering the never-log list and retention policies. Organized deliverables into scripts/, evidence/, and docs/ directories, and configured .gitignore to exclude local .db files.
**Doing next:** Task 14 (Threat Hunting - looking for attacks inside real-looking logs).
**Blocked by:** Needed a secure way to prevent a rogue administrator from deleting local log files to cover their tracks. Solved by defining a policy to ship logs over the network to a centralized WORM (Write-Once-Read-Many) server.
**One thing I learned:** Best practices for Git repository management in security projects include strictly separating source code from runtime data by utilizing .gitignore for local databases.

### Date: November 5, 2026
**Phase 3: Task 14 - SIEM Custom Detections (Part 1)**
* **Environment:** Configured a Wazuh v4.8 single-node SIEM manager via Docker.
* **Log Ingestion:** Mapped local offline logs (`auth_events.csv`, `payroll_audit_events.csv`, `web_access.log`) into the Wazuh `ossec.conf` for live monitoring.
* **Decoder Engineering:** Developed a custom regex decoder (`custom-csv`) in `local_decoder.xml` to parse the non-standard CSV fields.
* **Rule Creation:** Built baseline custom detection rules in `local_rules.xml` targeting:
  * Brute force authentication failures (Rule 100001).
  * Insider threat mass data exfiltration (Rule 100002).
  * Unauthorized salary modification (Rule 100003).
* **Testing & Validation:** Bypassed default SIEM log-tailing restrictions by injecting individual log lines into the live files. Successfully triggered all custom alerts in the Threat Hunting dashboard and captured evidence.
* **Next Steps:** Expand the ruleset to cover password spraying, impossible travel, and web attacks to meet the 9/13 lab requirement.


**Date:** November 6, 2026
**Done today:** Completed Task 15 (Incident Response Playbooks and Tabletop Exercise). Authored three incident playbooks (payroll data breach, ransomware, and insider salary leak) linked to Task 14 detections, detailing first 30-minute action steps, communication trees, and evidence preservation; conducted a tabletop exercise identifying three operational gaps, and established the governance rule for external breach notifications.**Doing next:** Transitioning into Phase 4 (Risk assessment view, final system hardening, and live security operations dashboard).**Blocked by:** None.One thing I learned: Structured 30-minute containment steps and pre-defined decision matrices eliminate panic and drastically reduce dwell time during high-severity security incidents.
