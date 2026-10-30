# Task 9: OWASP Assessment Findings

**Finding 1: Unauthenticated Admin Dashboard Access**
* **Category:** A01:2021 - Broken Access Control
* **Evidence:** `Task9_Admin_Access.jpg` 
* **Day 2 Threat Link:** Elevation of Privilege (STRIDE)

**Finding 2: Exposure of Sensitive Business Documents**
* **Category:** A02:2021 - Cryptographic Failures
* **Evidence:** `Task9_FTP_Exposed.jpg` 
* **Day 2 Threat Link:** Information Disclosure (STRIDE)

**Finding 3: SQL Injection Login Bypass**
* **Category:** A03:2021 - Injection
* **Evidence:** `Task9_SQLi_Login.req` 
* **Day 2 Threat Link:** Spoofing Identity (STRIDE)

**Finding 4: Negative Quantity Cart Manipulation**
* **Category:** A04:2021 - Insecure Design
* **Evidence:** `Task9_Negative_Cart.req` 
* **Day 2 Threat Link:** Tampering with Data (STRIDE)

**Finding 5: Verbose Stack Trace Leakage**
* **Category:** A05:2021 - Security Misconfiguration
* **Evidence:** `Task9_StackTrace_500.jpg` 
* **Day 2 Threat Link:** Information Disclosure (STRIDE)

**Finding 6: XML External Entity (XXE) File Read**
* **Category:** A06:2021 - Vulnerable and Outdated Components
* **Evidence:** `Task9_XXE_Passwd.jpg` 
* **Day 2 Threat Link:** Information Disclosure (STRIDE)

**Finding 7: Unrestricted Brute Force Attack**
* **Category:** A07:2021 - Identification and Authentication Failures
* **Evidence:** `Task9_BruteForce_Success.jpg` 
* **Day 2 Threat Link:** Spoofing Identity (STRIDE)

**Finding 8: JWT Algorithm Confusion (Alg: None)**
* **Category:** A08:2021 - Software and Data Integrity Failures
* **Evidence:** `Task9_JWT_Forge.jpg` 
* **Day 2 Threat Link:** Tampering / Elevation of Privilege (STRIDE)
