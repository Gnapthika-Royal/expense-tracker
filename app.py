from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# 🔹 Initialize Database
def init_db():
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    
    cur.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY,
            name TEXT,
            amount INTEGER,
            category TEXT
        )
    ''')
    
    conn.commit()
    conn.close()

init_db()

# 🔹 Home Page
@app.route('/')
def home():
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    
    cur.execute("SELECT * FROM expenses")
    data = cur.fetchall()
    
    conn.close()

    # Calculate total
    total = sum([row[2] for row in data])

    return render_template('index.html', expenses=data, total=total)

# 🔹 Add Expense
@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    amount = request.form['amount']
    category = request.form['category']

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    
    cur.execute(
        "INSERT INTO expenses (name, amount, category) VALUES (?, ?, ?)",
        (name, amount, category)
    )
    
    conn.commit()
    conn.close()

    return redirect('/')

# 🔹 Delete Expense
@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    
    cur.execute("DELETE FROM expenses WHERE id = ?", (id,))
    
    conn.commit()
    conn.close()

    return redirect('/')

# 🔹 Run App
app.run(debug=True)