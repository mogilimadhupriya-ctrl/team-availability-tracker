from flask import Flask, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)

conn = sqlite3.connect('team.db')
c = conn.cursor()

c.execute('''
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    available INTEGER
)
''')

c.execute("SELECT COUNT(*) FROM users")
count = c.fetchone()[0]

if count == 0:
    c.execute("INSERT INTO users(name,available) VALUES('John',1)")
    c.execute("INSERT INTO users(name,available) VALUES('Alice',0)")
    c.execute("INSERT INTO users(name,available) VALUES('Bob',1)")

conn.commit()
conn.close()

@app.route('/')
def home():
    conn = sqlite3.connect('team.db')
    c = conn.cursor()

    c.execute("SELECT * FROM users")
    users = c.fetchall()

    conn.close()

    return render_template('index.html', users=users)

@app.route('/toggle/<int:user_id>')
def toggle(user_id):
    conn = sqlite3.connect('team.db')
    c = conn.cursor()

    c.execute(
        "UPDATE users SET available = NOT available WHERE id=?",
        (user_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)