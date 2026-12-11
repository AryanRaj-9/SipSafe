from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path
from datetime import datetime

app=Flask(__name__)
app.secret_key="sipsafe-demo-key"
DB=Path(__file__).with_name("sipsafe.db")

def db():
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c

def init_db():
    with db() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS reports(
        id INTEGER PRIMARY KEY AUTOINCREMENT, location TEXT NOT NULL,
        concern TEXT NOT NULL, details TEXT, created_at TEXT NOT NULL)""")

@app.route("/")
def home(): return render_template("index.html")

@app.route("/awareness")
def awareness(): return render_template("awareness.html")

@app.route("/check")
def check(): return render_template("check.html")

@app.route("/report",methods=["GET","POST"])
def report():
    if request.method=="POST":
        location=request.form.get("location","").strip()
        concern=request.form.get("concern","").strip()
        details=request.form.get("details","").strip()
        if not location or not concern:
            flash("Please enter a location and select a concern.","error")
            return render_template("report.html")
        with db() as c:
            c.execute("INSERT INTO reports(location,concern,details,created_at) VALUES(?,?,?,?)",
              (location,concern,details,datetime.now().strftime("%d %b %Y, %I:%M %p")))
        flash("Observation saved in the local demo database.","success")
        return redirect(url_for("dashboard"))
    return render_template("report.html")

@app.route("/dashboard")
def dashboard():
    with db() as c: reports=c.execute("SELECT * FROM reports ORDER BY id DESC").fetchall()
    return render_template("dashboard.html",reports=reports)

@app.route("/clear-reports",methods=["POST"])
def clear_reports():
    with db() as c: c.execute("DELETE FROM reports")
    flash("Demo records cleared.","success")
    return redirect(url_for("dashboard"))

if __name__=="__main__":
    init_db()
    app.run(debug=True)
