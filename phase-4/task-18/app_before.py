import sqlite3, hashlib, pickle, os
from flask import Flask, request, render_template_string, send_file, session
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "supersecret123"
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

DB = sqlite3.connect(":memory:", check_same_thread=False)
DB.execute("CREATE TABLE payslips (employee_id INT, net_pay INT)")
DB.execute("INSERT INTO payslips VALUES (1, 85000), (2, 72000)")
DB.commit()

def hash_password(p):
    return hashlib.md5(p.encode()).hexdigest()

@app.route("/salary/<int:emp_id>")
def salary(emp_id):
    return str(DB.execute("SELECT net_pay FROM payslips WHERE employee_id = ?", (emp_id,)).fetchall())

@app.route("/search")
def search():
    return render_template_string("<h1>Results for " + request.args.get("q", "") + "</h1>")

@app.route("/download")
def download():
    return send_file("reports/" + secure_filename(request.args["file"]))

@app.route("/import", methods=["POST"])
def import_data():
    return str(pickle.loads(request.data))

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=False)
