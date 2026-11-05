# Task 12: Secure Code Review Report

## Automated & Manual Scan Findings

| File Name | Vulnerability (Planted Issue) | OWASP Category | Severity | Recommended Fix |
| :--- | :--- | :--- | :--- | :--- |
| `.env` / Config | Hardcoded Database and SMTP Passwords (`postgresql://admin...`) | A07:2021 - Identification and Auth Failures | Critical | Remove passwords from source code and load via secure environment variables or a secrets manager. |
| `app.py` | Hardcoded Flask Secret Key (`app.secret_key = "supersecret123"`) | A02:2021 - Cryptographic Failures | High | Use `os.environ.get('SECRET_KEY')` to load a strong, random key. |
| `app.py` | Hardcoded AWS Credentials (`AWS_ACCESS_KEY_ID` and `Secret`) | A07:2021 - Identification and Auth Failures | Critical | Remove from code; use AWS IAM roles or environment variables. |
| `app.py` | Weak Password Hashing (`hashlib.md5`) | A02:2021 - Cryptographic Failures | Critical | Replace MD5 with a strong, slow hashing algorithm like Argon2 or bcrypt. |
| `app.py` | SQL Injection in the `/login` route via f-string concatenation | A03:2021 - Injection | Critical | Use parameterized queries (e.g., `WHERE username = ? AND password = ?`) instead of f-strings. |
| `app.py` | Broken Access Control / IDOR in the `/salary/<int:emp_id>` route. | A01:2021 - Broken Access Control | High | Add a session check (e.g., `@login_required`) and verify the logged-in user matches `emp_id`. |
| `app.py` | Server-Side Template Injection (SSTI) / XSS in the `/search` route | A03:2021 - Injection | High | Use `render_template` with a static HTML file, or strictly sanitize/escape the input. |
| `app.py` | Path Traversal in the `/download` route | A01:2021 - Broken Access Control | High | Sanitize the `file` parameter using `werkzeug.utils.secure_filename` to prevent directory traversal. |
| `app.py` | Insecure Deserialization in the `/import` route via `pickle.loads` | A08:2021 - Software and Data Integrity Failures | Critical | Never unpickle untrusted data. Use secure data formats like JSON instead. |
| `app.py` | Security Misconfiguration via `app.run(host="0.0.0.0", debug=True)` | A05:2021 - Security Misconfiguration | Medium | Set `debug=False` for production environments. |
| `requirements.txt` | Outdated and Vulnerable Dependencies (e.g., `flask==1.1.2`) | A06:2021 - Vulnerable and Outdated Components | High | Update packages to their latest secure versions using standard package managers. |


## Tool Comparison
* **Semgrep & Bandit** caught the `md5` hashing, `pickle` usage, and SQL injection. 
* **Gitleaks** successfully caught the hardcoded AWS keys. 
* **Manual Review** was required to find the Broken Access Control (IDOR) on the `/salary` endpoint, as scanners lack the business logic context to know that viewing a salary requires authorization. Relying on just one tool—or skipping manual review—leaves logic flaws exposed.


## Incident Response: Handling Leaked Secrets in Git History
If a secret (like the hardcoded AWS keys) is accidentally committed to Git, simply deleting the line and making a new commit is insufficient, as the secret remains in the version history. The correct procedure is:
1. **Immediate Revocation:** Log into the service provider (AWS) and instantly revoke or deactivate the compromised key.
2. **Scrub the Git History:** Use specialized tools like `BFG Repo-Cleaner` or `git filter-repo` to permanently purge the specific text string from all previous commits.
3. **Force Push:** Execute a `git push --force` to overwrite the remote repository with the newly scrubbed history.
4. **Audit:** Review access logs to investigate if the leaked credential was exploited during the exposure window.
