# Daily Log
Copy one block per working day.

**Date:** Day 1
**Done today:** Initialized the Git repository for the Aegis-Shield project. Created the folder structure (`docs/`, `evidence/`) and added all standard project management and documentation templates.
**Doing next:** Task 2 (Setting up the vulnerable environment and threat modeling).
**Blocked by:** Getting a "Standard output is not a terminal" error when trying to bulk-create template files. Solved by creating them individually using the `nano` text editor.
**One thing I learned:** Proper repository structure and standardized templates are essential for maintaining a clean and professional cybersecurity project.

**Date:** Day 2
**Done today:** Set up the local vulnerable environment using OWASP Juice Shop. Created STRIDE threat models for the WorkforceOS architecture using OWASP Threat Dragon to identify potential security boundaries.
**Doing next:** Task 3 (Application enumeration and mapping).
**Blocked by:** N/A
**One thing I learned:** Using the STRIDE methodology makes it much easier to systematically identify specific threats.

**Date:** Day 3
**Done today:** Conducted initial enumeration and mapping of the vulnerable application. Identified key input fields, API endpoints, and potential attack surfaces.
**Doing next:** Task 4 (Testing for Injection vulnerabilities).
**Blocked by:** Mapping the hidden endpoints took longer than expected; had to carefully review proxy history to catch background API calls.
**One thing I learned:** Thorough reconnaissance is critical; missing a hidden endpoint means missing a potential vulnerability.

**Date:** Day 4
**Done today:** Tested for and successfully identified SQL Injection and Cross-Site Scripting (XSS) vulnerabilities within the application. Captured evidence screenshots.
**Doing next:** Task 5 (Testing for Broken Access Control).
**Blocked by:** Kept getting generic errors during the SQL injection login bypass. Had to spend extra time figuring out how to properly balance the single quotes and comment out the rest of the query.
**One thing I learned:** Input validation and parameterized queries are absolutely mandatory for preventing injection attacks.

**Date:** Day 5
**Done today:** Assessed the application for Broken Access Control and Insecure Direct Object References (IDOR). Accessed unauthorized user data.
**Doing next:** Task 6 (Documenting findings).
**Blocked by:** N/A
**One thing I learned:** Relying on hidden URLs or UI elements for security is ineffective against an attacker using an interception proxy.

**Date:** Day 6
**Done today:** Drafted the formal vulnerability report using `finding_template.md`. Documented the CVSS scores, remediation steps, and attached evidence for the discovered flaws.
**Doing next:** Task 7 (Authentication testing).
**Blocked by:** Calculating the CVSS v3 score correctly; had to re-read the scoring guide to make sure the environmental metrics accurately reflected our specific Juice Shop setup.
**One thing I learned:** Clear documentation is just as important as finding the exploit, as it allows developers to actually fix the issue.

**Date:** Day 7
**Done today:** Completed authentication vulnerability testing (login, registration, password reset, lockout, token expiry). Documented findings and committed to the `phase-2` tag.
**Doing next:** Task 8 (Data Protection).
**Blocked by:** Updating the Git tag. My new commits weren't showing up under `phase-2` on GitHub. Learned I had to use `git tag -f phase-2` locally and then force-push it with `git push -f origin phase-2`.
**One thing I learned:** Weak password policies and lack of rate limiting make brute-force and credential stuffing attacks trivial.

**Date:** Day 8
**Done today:** Completed Task 8 (Data Protection). Wrote a Python script using the cryptography library to encrypt and mask sensitive employee data. Wrote a Key Management Note.
**Doing next:** Task 9 (Testing the application against common attack categories).
**Blocked by:** Basic terminal navigation. Got temporarily stuck in the `nano` editor trying to save the daily log, and then had to figure out the exact `mv` command syntax to properly rename my evidence screenshot and move it into the `evidence/` folder.
**One thing I learned:** Encryption at rest protects against physical theft of data, but it doesn't protect against application-layer attacks like SQL injection.

**Date:** Day 9
**Done today:** Completed Task 9 (OWASP Top 10 assessment). Built a comprehensive test plan and recorded 8 findings mapped to Day 2 STRIDE models. Manually exploited Juice Shop to capture evidence, specifically bypassing the admin login using SQL Injection (`' OR 1=1--`) and accessing the restricted `/ftp` directory via forced browsing to expose sensitive documents like acquisitions.md.
**Doing next:** Task 10 (Comparing manual results with automated vulnerability scanners).
**Blocked by:** Getting JWT tokens to decode properly in Burp; had to install the JSON Web Tokens extension to cleanly modify the header to "Alg: None".
**One thing I learned:** Broken Access Control is often the easiest to exploit because it relies on human logic errors rather than complex code manipulation.

Date: Day 10
Done today: Executed automated scanning using Nmap for port discovery and OWASP ZAP for active spidering and fuzzing against the Juice Shop target. Triaged the ZAP report findings, confirming True Positives like SQL Injection, Missing Anti-clickjacking Headers, and CORS misconfigurations, while suppressing false positives like Unix Timestamp disclosure.Doing next: Task 11 (Manual Proof of Concepts).Blocked by: Sifting through the large ZAP report to filter out the noise took careful manual review.One thing I learned: Automated scanners are excellent for catching misconfigurations and low-hanging fruit, but human triage is mandatory to validate findings and eliminate false positives.

Date: Day 11
Done today: Completed Task 11 by manually reproducing SQL Injection (Authentication Bypass), DOM XSS, and Broken Access Control vulnerabilities. Captured evidence screenshots and authored Task11_Prove_It.md with root causes, developer fixes, and business impacts. Committed and pushed all documentation to GitHub under the phase-3 tag.Doing next: Task 12 (Finalizing Phase 3 Reporting).Blocked by: Navigating directly to the BAC administration URL threw a 403 Forbidden error initially. Solved by authenticating as an admin via SQL injection first before forcing the route.One thing I learned: Visual evidence is critical in VAPT reporting; capturing the payload and the server's response in a single screenshot provides undeniable proof for developers.
