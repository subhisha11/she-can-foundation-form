from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create database table
conn = sqlite3.connect('submissions.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS submissions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    message TEXT
)
''')

conn.commit()
conn.close()


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']

    conn = sqlite3.connect('submissions.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO submissions(name,email,message) VALUES(?,?,?)",
        (name, email, message)
    )

    conn.commit()
    conn.close()

    return render_template('success.html')


@app.route('/admin')
def admin():
    conn = sqlite3.connect('submissions.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM submissions")
    data = cursor.fetchall()

    conn.close()

    return render_template('admin.html', data=data)


if __name__ == '__main__':
    app.run(debug=True)