# Task 11: Vulnerability Proof of Concepts

## 1. SQL Injection (Authentication Bypass)
**Root Cause & Fix**
The code currently builds database commands by directly pasting user input into the SQL string. To fix this, developers must use Parameterized Queries (Prepared Statements). This ensures the database treats the input `' OR 1=1--` strictly as standard text, rather than executable SQL logic.

**Regression Test**
Create an automated test that sends a login POST request using `' OR 1=1--` as the email. The test passes only if the server rejects the login, returns a `401 Unauthorized` status, and provides no authentication token.

**Business Impact**
An attacker can use this flaw to bypass the login screen completely without knowing any passwords. If exploited in a live environment, they would gain instant administrative access to view sensitive employee data, steal funds, or alter compliance records, leading to massive financial loss and regulatory penalties.

## 2. Cross-Site Scripting (DOM XSS in Search)
**Root Cause & Fix**
The application takes untrusted user input from the search bar and reflects it directly into the webpage's Document Object Model (DOM) without escaping special HTML characters. To fix this, developers must implement strict Context-Aware Output Encoding. Special characters (like `<`, `>`, `"`) must be converted into safe HTML entities so the browser treats the input as text, not executable code.

**Regression Test**
Write an automated UI test (using Cypress or Selenium) that submits the payload `<script>alert(1)</script>` into the search bar. The test passes only if the literal text `<script>alert(1)</script>` is safely displayed on the screen as a search result and no JavaScript executes.

**Business Impact**
If an attacker sends a malicious search link to a payroll administrator and they click it, the script executes inside the administrator's browser session. The attacker could silently steal the admin's session tokens, hijack their account, and view or modify highly sensitive employee salary data on their behalf.


## 3. Broken Access Control (Administration Page Access)
**Root Cause & Fix**
The application relies on "security by obscurity" by simply hiding the Administration link from the UI menu, but it fails to enforce actual authorization checks. To fix this, developers must implement strict Role-Based Access Control (RBAC). Both the frontend route guard and the backend API endpoints must verify that the user's active session token contains an `admin` role before serving the page or its data.

**Regression Test**
Write an automated integration test that attempts to send a `GET` request to the administration API endpoints using a standard user's session token. The test passes only if the server rejects the request with a `403 Forbidden` status code.

**Business Impact**
If a payroll system suffers from this flaw, a standard employee could simply guess or discover the URL for the administrative payroll dashboard. They could navigate directly to it and view executive salaries, alter their own hourly pay rate, or approve their own fraudulent bonus requests, completely undermining organizational hierarchy and financial controls.


Prioritization in a Payroll Product
I would fix the SQL Injection (Authentication Bypass) first.Defense: SQL Injection represents a catastrophic failure of the system's "front door." While XSS requires actively tricking an administrator into clicking a malicious link, and Broken Access Control often requires an attacker to at least have a standard employee account first, the SQLi authentication bypass allows an entirely anonymous, external attacker to instantly log in as an administrator. In a payroll environment, this grants immediate, unauthenticated access to modify salary data and redirect direct deposits, leading to instant financial theft.
