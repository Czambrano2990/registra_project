from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host = "127.0.0.1",
    user = "root",
    password = "Meep889",
    database = "db_registra1"
)

cursor = db.cursor()

@app.route('/')
def form():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])

def submit():
    first = request.form['first_name']
    last = request.form['last_name']
    birth = request.form['birth_date']
    email = request.form['email']

    query = "INSERT INTO tbl_student (first_name, last_name, birth_date, email) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (first, last, birth, email))
    db.commit()

    return "Student information added successfully!"

if __name__ == "__main__":
    app.run(debug=True)