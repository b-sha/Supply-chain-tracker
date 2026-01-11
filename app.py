from flask import Flask, request, jsonify, render_template, redirect, session
from blockchain import Blockchain
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'secret123'  # Needed for session

blockchain = Blockchain()

# ----------------- User Routes -----------------
@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])
        role = request.form['role']
        try:
            conn = sqlite3.connect('database.db')
            c = conn.cursor()
            c.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", (username, password, role))
            conn.commit()
            conn.close()
            return redirect('/login')
        except sqlite3.IntegrityError:
            return render_template('register.html', error="Username already exists")
    return render_template('register.html')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute("SELECT password, role FROM users WHERE username=?", (username,))
        row = c.fetchone()
        conn.close()
        
        if row and check_password_hash(row[0], password):
            session['username'] = username
            session['role'] = row[1]
            return redirect('/')
        else:
            return render_template('login.html', error="Invalid credentials. Please try again.")
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

# ----------------- Blockchain Routes -----------------
@app.route('/')
def home():
    if 'username' not in session:
        return redirect('/login')
    return render_template('index.html', username=session['username'], role=session['role'])

@app.route('/add_update', methods=['POST'])
def add_update():
    if 'username' not in session:
        return jsonify({'message':'Not logged in'}), 401

    data = request.get_json()
    required_fields = ['product_id','location','status']
    if not all(field in data for field in required_fields):
        return jsonify({'message':'Missing fields'}), 400

    previous_hash = blockchain.chain[-1]['hash'] if len(blockchain.chain)>0 else '0'
    block = blockchain.create_block(
        data['product_id'],
        data['location'],
        data['status'],
        previous_hash,
        updated_by=session['username']  # Changed to username instead of role
    )
    return jsonify({'message':f'Block added for product {block["product_id"]}', 'block':block}),201

@app.route('/get_chain')
def get_chain():
    if 'username' not in session:
        return jsonify({'message':'Not logged in'}), 401
    return jsonify({'chain': blockchain.get_chain()})

@app.route('/is_valid')
def is_valid():
    if 'username' not in session:
        return jsonify({'message':'Not logged in'}), 401
    return jsonify({'is_valid': blockchain.is_chain_valid()})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)