import csv, sys

csv_file = sys.argv[1]
violations = []

with open(csv_file, newline="") as f:
    for row in csv.DictReader(f):
        if row["account_status"] != "ACTIVE":
            continue
        uid = row["user_id"]
        if row["hr_status"] == "RESIGNED":
            violations.append(f"[HIGH]     {uid}: Active leaver account")
        if int(row["days_since_login"]) > 90:
            violations.append(f"[MEDIUM]   {uid}: Dormant account (>90 days)")
        if row["account_type"] == "SHARED":
            violations.append(f"[CRITICAL] {uid}: Shared account without ownership")
        if row["role"] == "ADMIN" and row["mfa_enabled"] != "Y":
            violations.append(f"[CRITICAL] {uid}: Admin account without MFA")

print(f"Auditing: {csv_file}")
for v in violations:
    print(" ", v)
print(f"Total Violations Found: {len(violations)}")
