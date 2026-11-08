# Application Audit Logging Specification

## 1. Schema Design
The audit log schema captures: `id`, `timestamp` (When), `actor` (Who), `source_ip` (Where), `action` (What), `target_employee`, `old_value` (Before), `new_value` (After), `result`, `prev_hash`, and `curr_hash`.

## 2. Tamper-Evident Mechanism
Every log entry calculates its `curr_hash` by hashing its own fields along with the `prev_hash`. If historical data is altered, the calculated hash will not match the stored hash, breaking the chain.

## 3. Never-Log List
1. Plaintext passwords or cryptographic salts.
2. Active session tokens or API keys.
3. Full banking or routing numbers (log only last 4 digits).

## 4. Retention & Anti-Deletion Strategy
* **Retention:** Active logs kept for 90 days; archived cold storage for 3 years.
* **Preventing Admin Deletion:** Logs are shipped in real-time to an external, append-only centralized server (WORM storage). Local system administrators cannot modify or delete these remote historical records.
