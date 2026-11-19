# Hosting Choices & Sensitive-Content Safety

## Static Hosting Comparison

| Platform | Free Tier Price | Key Free Limits | Ease of Setup | Best Fit |
| :--- | :--- | :--- | :--- | :--- |
| **GitHub Pages** | $0 (public repos) | 1 GB site size, 100 GB/month soft bandwidth, 10 builds/hr | Very easy (`mkdocs gh-deploy`) | Security Hub docs & portfolios |
| **Netlify** | $0 (Free plan) | 300 credits/month (~15 GB bandwidth or ~20 deploys) | Easy (GitHub auto-deploy) | Private repos & deploy previews |
| **Vercel** | $0 (Hobby) | 100 GB bandwidth/month, 100 deploys/day | Easy (GitHub auto-deploy) | Personal web apps & static hubs |

*Monitoring Stack Note:* Free static hosting is ideal for publishing read-only security evidence. Running a live SIEM (like Wazuh) requires a local VM or a small paid VPS, so this Hub shares sanitized rule logic and static evidence instead of exposing live monitoring infrastructure.

## Sensitive-Content Checklist
- [x] **No real personal data:** All names, payroll figures, and logs are synthetic training data.
- [x] **No secrets or credentials:** Verified via `grep` scan across `docs/` for API keys, tokens, passwords, and private emails.
- [x] **No weaponized exploit payloads:** Findings describe impact and remediation without runnable attack scripts targeting real systems.
- [x] **Lab kept strictly private:** Vulnerable containers remain bound to `127.0.0.1` locally and are never hosted publicly.
- [x] **Disclaimers included:** Fictional training data notice on the homepage and educational/non-legal-advice disclaimer on the Risk Register.

## Think For Yourself: Three Items Never to Publish
1. **Real credentials, API keys, or session tokens:** Automated bots scrape public GitHub repositories within minutes, leading to immediate account or cloud takeover.
2. **Real personal data (PII) or customer records:** Even a small sample violates privacy laws (such as India's DPDP Act 2023 and GDPR) and exposes real individuals to identity theft.
3. **Publicly accessible vulnerable labs or weaponized exploit chains:** Hosting an intentionally vulnerable app online invites real attackers to compromise the host or reuse the infrastructure maliciously.
