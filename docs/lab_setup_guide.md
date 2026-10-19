# Aegis Shield: Isolated Lab Setup Guide (Task 4)

## Architecture
- **Host:** Kali Linux Virtual Machine
- **Network Bind:** `127.0.0.1` (Strictly local, no external routing)
- **Targets:**
  - OWASP Juice Shop (Port `3000`)
  - DVWA - Damn Vulnerable Web App (Port `8081`) + MariaDB Database

## Rebuild from scratch in 10 minutes (The "Think for yourself" question)
1. **Prerequisites:** Ensure Docker and `docker-compose` are installed on the host.
2. **Fetch Config:** Pull `docker-compose.lab.yml` from the `aegis-shield` repository.
3. **Launch:** Run `docker-compose -f docker-compose.lab.yml up -d`
4. **Verify:** Run `ss -tulpn | grep -E '3000|8081'` to prove the containers are bound exclusively to the localhost interface.

## Legal and Ethical Rules
Testing other people's systems without explicit, written permission is a felony under cybersecurity laws (e.g., the Computer Fraud and Abuse Act). An isolated lab ensures our payloads, scanners, and tests are entirely confined to infrastructure we explicitly own and control, eliminating the risk of accidental damage to production systems.
