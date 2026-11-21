# Hosting

## Comparison

Figures checked on 19 November 2026 from each provider's documentation and pricing pages.

| | GitHub Pages | Netlify | Vercel | Render |
| :--- | :--- | :--- | :--- | :--- |
| **Price** | Free for public repos only | Free plan (paid from $9/mo) | Free Hobby plan (non-commercial) | Free for Static Sites |
| **Private repository** | Not on personal free account | Yes, on free plan | Yes, on Hobby plan | Yes, on free plan |
| **Free limits** | 1 GB site, 100 GB/mo bandwidth | 100 GB bandwidth (credit-based) | 100 GB bandwidth | 100 GB/mo bandwidth |
| **Ease** | Easiest, but public repos only | Connect repo, set base & publish dir | Import repo, set root dir & build cmd | Connect repo, set root dir & build cmd |

## Choice

**Chosen host:** Render (Static Site).

Chosen because Render hosts static sites from a **private GitHub repository** for free with automatic HTTPS and deploys on every push, unlike GitHub Pages on a personal free account.

## Publishing settings

| Setting | Value |
| :--- | :--- |
| Service Type | Static Site |
| Branch | `main` |
| Root Directory | `phase-4/task-17/hub` |
| Build Command | `pip install -r requirements.txt && mkdocs build --strict` |
| Publish Directory | `site` |

Only the built `site` folder is served. The rest of the repository, including the vulnerable lab, is not published.

## Live URL

- **Aegis Security Hub:** https://aegis-security-hub-sr39.onrender.com/
