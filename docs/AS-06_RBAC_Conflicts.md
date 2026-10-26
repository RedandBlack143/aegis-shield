# AS-06: RBAC Conflicts and Justifications

## 3 Dangerous Combinations (Separation of Duties)
1. **Running AND Approving Payroll:** If a single role (e.g., HR) can both run the payroll batches and approve them, they could easily add a "ghost employee" and approve the fraudulent payment. 
   * **Fix:** HR sets up and runs the payroll, but a separate Finance Manager must independently review and approve the run before funds are disbursed.
2. **Changing User Roles AND Viewing Audit Logs:** If an IT Admin can change roles and also view/clear the audit logs, they could grant themselves financial access, commit fraud, and delete the log evidence.
   * **Fix:** Stream all administrative audit logs to an external, append-only SIEM (Security Information and Event Management) system that IT Admins cannot alter or delete.
3. **Running Payroll AND Editing Ledger Entries:** If HR can both manipulate payroll and edit the main financial ledger, they can falsify accounting records to hide unauthorized salary changes.
   * **Fix:** HR manages payroll generation, while only the Accounting/Finance role is authorized to post the final entries into the company ledger.

## Response to the HR Manager
**HR Manager Request:** "I need Admin rights 'just in case'."
**Response:** Administrative privileges are restricted exclusively to IT operations personnel to strictly enforce the principle of least privilege and protect our sensitive system configurations. Granting broad admin rights increases the risk of catastrophic data breaches should your account ever become compromised. If you require emergency access to a specific administrative function, we can temporarily route an audited access request through the IT service desk.
