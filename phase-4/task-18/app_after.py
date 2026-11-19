import sqlite3, json, os
from flask import Flask, request, jsonify, send_from_directory, session
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", os.urandom(32))

DB = sqlite3.connect(":memory:", check_same_thread=False)
DB.execute("CREATE TABLE payslips (employee_id INT, net_pay INT)")
DB.execute("INSERT INTO payslips VALUES (1, 85000), (2, 72000)")
DB.commit()

def hash_password(p):
    return generate_password_hash(p)

@app.route("/salary/<int:emp_id>")
def salary(emp_id):
    if "uid" not in session:
        return jsonify({"error": "Unauthorized"}), 401
    if session.get("role") != "admin" and session.get("uid") != emp_id:
        return jsonify({"error": "Forbidden"}), 403
    rows = DB.execute("SELECT net_pay FROM payslips WHERE employee_id = ?", (emp_id,)).fetchall()
    return jsonify({"employee_id": emp_id, "payslips": [r[0] for r in rows]})

@app.route("/search")
def search():
    q = request.args.get("q", "")
    return jsonify({"query": q, "results": []})

@app.route("/download")
def download():
    safe_name = secure_filename(request.args.get("file", ""))
    return send_from_directory("reports", safe_name)

@app.route("/import", methods=["POST"])
def import_data():
    data = json.loads(request.data.decode("utf-8"))
    return jsonify({"imported": data})

if __name__ == "__main__":
    app.run(host="127.0.0.1", debug=False)
