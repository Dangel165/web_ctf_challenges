from flask import Flask, render_template, request, redirect, session
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

def read_flag():
    try:
        with open('templates/hidden_resources/flag.txt', 'r', encoding='utf-8') as f:
            return f.read().strip()
    except:
        return 'FLAG_NOT_FOUND'

if not os.path.exists('templates/hidden_resources'):
    os.makedirs('templates/hidden_resources')
    with open('templates/hidden_resources/flag.txt', 'w', encoding='utf-8') as f:
        f.write('APS{sql_1nj3ct10n_m4st3r}')

FLAG = read_flag()

users = {
    'user1': 'password123',
    'admin': FLAG
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        
        if username in users and users[username] == password:
            session['user'] = username
            return redirect('/dashboard')
        elif "' OR '1'='1" in username or "' OR '1'='1" in password:
            session['user'] = 'admin'
            return redirect('/dashboard')
            
        return render_template('login.html', error='로그인 실패')
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/login')
    
    if session['user'] == 'admin':
        return render_template('dashboard.html', flag=FLAG)
    return render_template('dashboard.html', flag=None)

if __name__ == '__main__':
    app.run(port=5001, debug=True)
