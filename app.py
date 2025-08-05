from flask import Flask, request, render_template, redirect
import sqlite3

app = Flask(__name__)
DATABASE = 'data.db'

# Step 1: Initialize DB
def init_db():
    with sqlite3.connect(DATABASE) as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                email TEXT,
                message TEXT UNIQUE
            )
        ''')

# Step 2: Home Page with Form
@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        with sqlite3.connect(DATABASE) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM entries WHERE message = ?", (message,))
            if cursor.fetchone():
                return render_template('form.html', status="Duplicate entry! Not saved.")
            else:
                cursor.execute("INSERT INTO entries (name, email, message) VALUES (?, ?, ?)",
                               (name, email, message))
                conn.commit()
                return render_template('form.html', status="Data saved successfully!")

    return render_template('form.html', status="")

# Step 3: Run
if __name__ == '__main__':
    init_db()
    app.run(debug=True)
