
import os
import mysql.connector
from dotenv import load_dotenv
from flask import Flask, render_template

app = Flask(__name__)

# Load private environment variables
load_dotenv()

# Connect to MySQL database
db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

print("MySQL Database Connected Successfully!")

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

