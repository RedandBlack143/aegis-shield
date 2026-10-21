# Task 1: Data Classification Summary

## The "Think for yourself" Question

Is a name by itself personal data? A name plus department? Decide where the line is and explain. A name by itself (e.g., "John Smith") is generally *not* personal data because there are thousands of people with that name; it lacks the context to uniquely identify a single individual. However, a name plus a department (e.g., "John Smith in HR") *is* personal data. The "line" is crossed the moment combined data points allow you to single out a specific human being from a crowd.

## Classification Summary

| Sensitivity Level | Column Count |
| :--- | :--- |
| Internal | 28 |
| Restricted | 5 |
| Confidential | 136 |
| Public | 0 |

## Hardest Columns Reasoning (Top 5 Examples)

1. **`work_email` (Confidential):** Work email identifies an employee; treat consistently wherever reused as a login.
2. **`employee_id` (Internal):** Links records to an identifiable employee across tables, so it is personal data even without a name.
3. **`reason` (Restricted):** Free-text leave reason may disclose health, family, or other sensitive personal circumstances.
4. **`gender` (Restricted):** Particularly sensitive employee information; access should be narrowly limited.
5. **`full_name` (Confidential):** Employee-linked personal or employment information; restrict to authorized HR and relevant managers.
