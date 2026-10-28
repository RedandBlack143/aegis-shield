from cryptography.fernet import Fernet, InvalidToken
import random

# 1. Create 20 fake employee rows
names = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Heidi", "Ivan", "Judy",
         "Mallory", "Niaj", "Olivia", "Peggy", "Rupert", "Sybil", "Trent", "Victor", "Walter", "Zoe"]

employees = []
for name in names:
    salary = random.randint(40000, 150000)
    bank_acc = f"{random.randint(1000000000, 9999999999)}" # 10 digit account
    employees.append({"name": name, "salary": str(salary), "bank_account": bank_acc})

# 2. Generate a secure key and encrypt the fields
correct_key = Fernet.generate_key()
cipher = Fernet(correct_key)

# Generate a fake/wrong key for testing
wrong_key = Fernet.generate_key()
wrong_cipher = Fernet(wrong_key)

print("\n--- 1 & 2. ENCRYPTION DEMO ---")
encrypted_employees = []
for emp in employees:
    enc_salary = cipher.encrypt(emp["salary"].encode())
    enc_bank = cipher.encrypt(emp["bank_account"].encode())
    
    encrypted_employees.append({
        "name": emp["name"],
        "enc_salary": enc_salary,
        "enc_bank": enc_bank
    })

sample_emp = encrypted_employees[0]
print(f"Sample Encrypted Data for {sample_emp['name']}:")
print(f"Encrypted Salary: {sample_emp['enc_salary']}")
print(f"Encrypted Bank: {sample_emp['enc_bank']}")

# 3. Show decryption needs the key, and the wrong key fails
print("\n--- 3. DECRYPTION SECRECY TEST ---")
print("Attempting decryption with the CORRECT key...")
dec_salary = cipher.decrypt(sample_emp['enc_salary']).decode()
print(f"Success! Decrypted Salary: ${dec_salary}")

print("\nAttempting decryption with the WRONG key...")
try:
    wrong_cipher.decrypt(sample_emp['enc_salary'])
except InvalidToken:
    print("Access Denied! InvalidToken exception caught. The data cannot be read without the correct key.")

# 4. Write a masking function for display
print("\n--- 4. DATA MASKING FOR DISPLAY ---")
def mask_bank_account(account_str):
    return f"XXXX-XXXX-{account_str[-4:]}"

def mask_salary(salary_str):
    salary = int(salary_str)
    if salary < 60000: return "Band A (Under $60k)"
    elif salary < 100000: return "Band B ($60k - $100k)"
    else: return "Band C (Over $100k)"

original_emp = employees[0]
print(f"Displaying UI masked data for {original_emp['name']}:")
print(f"Bank Account | Original: {original_emp['bank_account']} -> Masked UI: {mask_bank_account(original_emp['bank_account'])}")
print(f"Salary       | Original: ${original_emp['salary']} -> Masked UI: {mask_salary(original_emp['salary'])}\n")
