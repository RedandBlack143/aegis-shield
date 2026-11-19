import importlib, os

mod_name = os.environ.get("APP_MODULE", "app_before")
app_module = importlib.import_module(mod_name)
app = app_module.app

def test_unauthenticated_salary_blocked():
    client = app.test_client()
    resp = client.get("/salary/1")
    assert resp.status_code == 401

def test_idor_other_employee_blocked():
    client = app.test_client()
    with client.session_transaction() as sess:
        sess["uid"] = 2
        sess["role"] = "employee"
    resp = client.get("/salary/1")
    assert resp.status_code == 403

def test_employee_own_salary_allowed():
    client = app.test_client()
    with client.session_transaction() as sess:
        sess["uid"] = 1
        sess["role"] = "employee"
    resp = client.get("/salary/1")
    assert resp.status_code == 200

def test_admin_salary_allowed():
    client = app.test_client()
    with client.session_transaction() as sess:
        sess["uid"] = 99
        sess["role"] = "admin"
    resp = client.get("/salary/1")
    assert resp.status_code == 200
