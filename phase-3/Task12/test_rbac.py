import pytest

def check_access(role, resource):
    matrix = {
        "admin": ["dashboard", "payroll", "settings"],
        "employee": ["dashboard"],
        "manager": ["dashboard", "payroll"]
    }
    return resource in matrix.get(role, [])

def test_admin_dashboard(): assert check_access("admin", "dashboard")
def test_admin_payroll(): assert check_access("admin", "payroll")
def test_admin_settings(): assert check_access("admin", "settings")
def test_employee_dashboard(): assert check_access("employee", "dashboard")
def test_employee_payroll_denied(): assert not check_access("employee", "payroll")
def test_employee_settings_denied(): assert not check_access("employee", "settings")
def test_manager_dashboard(): assert check_access("manager", "dashboard")
def test_manager_payroll(): assert check_access("manager", "payroll")
def test_manager_settings_denied(): assert not check_access("manager", "settings")
def test_invalid_role(): assert not check_access("guest", "dashboard")
