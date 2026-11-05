import sqlite3
import hashlib

def generate_hash(data_string):
    return hashlib.sha256(data_string.encode()).hexdigest()

def setup_db(cursor):
    cursor.execute("DROP TABLE IF EXISTS audit_log")
    cursor.execute('''
    CREATE TABLE audit_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT, actor TEXT, source_ip TEXT, action TEXT, 
        target_employee TEXT, old_value TEXT, new_value TEXT, 
        result TEXT, prev_hash TEXT, curr_hash TEXT
    )''')

def add_log_entry(cursor, timestamp, actor, source_ip, action, target_employee, old_value, new_value, result):
    cursor.execute("SELECT curr_hash FROM audit_log ORDER BY id DESC LIMIT 1")
    row = cursor.fetchone()
    prev_hash = row[0] if row else "0" * 64

    data_to_hash = f"{timestamp}|{actor}|{source_ip}|{action}|{target_employee}|{old_value}|{new_value}|{result}|{prev_hash}"
    curr_hash = generate_hash(data_to_hash)

    cursor.execute('''
    INSERT INTO audit_log (timestamp, actor, source_ip, action, target_employee, old_value, new_value, result, prev_hash, curr_hash)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (timestamp, actor, source_ip, action, target_employee, old_value, new_value, result, prev_hash, curr_hash))
    print(f"[+] Log Added: {actor} performed {action}")

def verify_integrity(cursor):
    print("\n[*] Starting Integrity Check...")
    cursor.execute("SELECT * FROM audit_log ORDER BY id ASC")
    rows = cursor.fetchall()
    expected_prev = "0" * 64

    for row in rows:
        id, ts, actor, ip, action, target, old_v, new_v, res, p_hash, c_hash = row
        if p_hash != expected_prev:
            print(f"[!] ALERT: Chain broken at ID {id}!")
            return False
        recalc = f"{ts}|{actor}|{ip}|{action}|{target}|{old_v}|{new_v}|{res}|{p_hash}"
        if generate_hash(recalc) != c_hash:
            print(f"[!] ALERT: Data tampering detected at ID {id}!")
            return False
        expected_prev = c_hash
    print("[+] Integrity Verified: All logs are secure.\n")
    return True

if __name__ == "__main__":
    conn = sqlite3.connect("audit.db")
    cursor = conn.cursor()
    setup_db(cursor)

    print("--- 1. Generating Normal Logs ---")
    add_log_entry(cursor, "2026-11-05 10:00:00", "admin", "192.168.1.5", "VIEW_SALARY", "EMP-001", "N/A", "N/A", "OK")
    add_log_entry(cursor, "2026-11-05 10:05:00", "admin", "192.168.1.5", "UPDATE_SALARY", "EMP-042", "50000", "80000", "OK")
    verify_integrity(cursor)

    print("--- 2. Simulating Malicious Tampering ---")
    cursor.execute("UPDATE audit_log SET new_value = '180000' WHERE id = 2")
    conn.commit()

    print("--- 3. Running the Integrity Checker ---")
    verify_integrity(cursor)
