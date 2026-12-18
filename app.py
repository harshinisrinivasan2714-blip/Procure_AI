
from flask import Flask, render_template
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="harsh$12345",
    database="procure_ai"
)
print("MySQL Database Connected Successfully!")
hashed_password = generate_password_hash("test123")

cursor = db.cursor()

cursor.execute(
    "UPDATE employees SET password = %s WHERE email = %s",
    (hashed_password, "harshini@test.com")
)

db.commit()
cursor.close()

print("Employee password secured successfully!")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")
@app.route("/request")
def purchase_request():
    return render_template("request.html")

if __name__ == "__main__":
    app.run(debug=True)
