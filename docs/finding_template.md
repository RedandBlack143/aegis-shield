# Authentication Findings Report

## Finding 1: Weak Password Policy Enforcement
**Description:** The application allows users to set and log in with extremely weak, easily guessable passwords (such as `admin`). There are no password complexity or minimum length requirements enforced by the backend.
**Steps to Reproduce:**
1. Navigate to the login page.
2. Enter a valid user email (e.g., `john@gmail.com`).
3. Enter a weak password like `admin`.
4. Click Log In and observe that the application grants access without prompting for a password change.
**Evidence:** 
* F-01_Weak_Passwords.png
**Impact:** Without a strong password policy, attackers can easily guess or brute-force user credentials, leading to unauthorized access and data breaches.
**Recommendations for Aura Workforce:**
* Enforce a strict password policy requiring a minimum of 12 characters, mixing uppercase, lowercase, numbers, and symbols.
* Mandate Multi-Factor Authentication (MFA).

## Finding 2: Missing Account Lockout Mechanism
**Description:** The login portal does not implement any rate limiting or account lockout controls. A user (or attacker) can submit an unlimited number of incorrect password attempts without the account being temporarily disabled.
**Steps to Reproduce:**
1. Navigate to the login page.
2. Enter a target user's email.
3. Rapidly submit incorrect passwords dozens of times.
4. Observe that the application only returns an "Invalid email or password" error and never locks the account or throttles the requests.
**Evidence:** 
* F-02_Missing_Lockout.png
**Impact:** The lack of rate limiting allows attackers to launch automated brute-force or credential-stuffing attacks against user accounts indefinitely until they guess the correct password.
**Recommendations for Aura Workforce:**
* Implement an account lockout mechanism that temporarily disables the account for 15-30 minutes after 5 consecutive failed login attempts.
* Introduce rate-limiting on the login endpoint to slow down automated scripts.

## Finding 3: Insecure Password Reset (Security Questions)
**Description:** The password reset flow relies on static security questions (e.g., "Mother's maiden name?") to verify user identity. These questions are often easily guessable or discoverable through Open-Source Intelligence (OSINT).
**Steps to Reproduce:**
1. Navigate to the Forgot Password page.
2. Enter the target user's email address.
3. The application reveals the user's security question. 
4. Provide the guessed or researched answer and submit a new password.
5. Successfully log in with the newly set password.
**Evidence:** 
* F-03_Insecure_Password_Reset.png
**Impact:** Relying on public or static knowledge allows attackers to bypass the primary password and fully take over an account without needing access to the user's email inbox.
**Recommendations for Aura Workforce:**
* Deprecate security questions entirely.
* Implement a secure password reset flow that sends a time-bound, single-use cryptographic link or OTP (One-Time Password) directly to the user's verified email address or SMS.

## Finding 4: Broken Session Management (Session Not Invalidated on Logout)
**Description:** The backend server fails to properly invalidate or destroy the JSON Web Token (JWT) when a user logs out. The token remains fully active and can be used to authenticate API requests indefinitely.
**Steps to Reproduce:**
1. Log in and capture the active session token (JWT) using the browser's Network tab.
2. Click the Logout button in the application UI.
3. Open a terminal and use `curl` to send a request to `/rest/user/whoami`, injecting the captured session token in the Authorization header.
4. Observe that the server responds with a `200 OK` and returns the user's account data, proving the token is still valid.
**Evidence:** 
* F-04_Session_Not_Invalidated.png
**Impact:** If a session token is intercepted or stolen, an attacker can maintain persistent access to the account even if the legitimate user attempts to terminate the session by logging out.
**Recommendations for Aura Workforce:**
* Implement a backend token blocklist (or use stateful sessions) to actively reject tokens once a user triggers the logout function.
* Enforce strict token expiry (e.g., maximum 30 minutes of idle time) to shrink the window of opportunity for stolen tokens.

## Finding 5: Insecure Password Hashing and Client-Side Exposure (MD5)
**Description:** The application utilizes the deprecated and cryptographically broken MD5 algorithm to hash user passwords. Furthermore, the backend insecurely exposes these hashes by including them in JSON API responses sent to the client.
**Steps to Reproduce:**
1. Open Developer Tools (F12) and navigate to the Network tab.
2. Trigger an application function that retrieves user data.
3. Inspect the JSON response body for the captured request. Note that the application returns the user's MD5 password hash.
4. Copy the exposed hash and enter it into a publicly available MD5 decryption or lookup tool.
5. Observe that the hash is immediately cracked to reveal the plaintext password.
**Evidence:**
* F-05_Insecure_Hashing.png
* F-05_MD5_Cracked.png
**Impact:** MD5 is an obsolete hashing algorithm vulnerable to rapid cracking. Exposing these hashes client-side allows any attacker to easily recover plaintext passwords, leading to total account takeover. 
**Recommendations for Aura Workforce:**
* Immediately replace MD5 with a modern, computationally expensive hashing algorithm such as bcrypt, Argon2id, or PBKDF2 with a unique salt.
* Modify backend API controllers to strictly sanitize all client-facing responses, ensuring password hashes are never transmitted to the browser.
