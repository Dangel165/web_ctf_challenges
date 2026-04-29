from flask import Flask, render_template, request, session, redirect
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'super_secret_key_9876'

if not os.path.exists('templates/vault'):
    os.makedirs('templates/vault')
    with open('templates/vault/flag.txt', 'w', encoding='utf-8') as f:
        f.write('APS{ch41n3d_sqli_f1l3_r34d}')

def get_db():
    conn = sqlite3.connect(':memory:')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('''CREATE TABLE users (
        id INTEGER PRIMARY KEY,
        username TEXT,
        password TEXT,
        role TEXT,
        secret_path TEXT
    )''')
    c.execute("INSERT INTO users VALUES (1, 'guest', 'guest123', 'user', '')")
    c.execute("INSERT INTO users VALUES (2, 'admin', 'impossible_to_guess_admin_password_xyz789', 'admin', 'templates/vault/flag.txt')")
    conn.commit()
    return conn

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        conn = get_db()
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        try:
            user = conn.execute(query).fetchone()
            if user:
                session['user'] = dict(user)
                return redirect('/profile')
        except Exception as e:
            return render_template('login.html', error=str(e))
        return render_template('login.html', error='로그인 실패')
    return render_template('login.html')

@app.route('/profile')
def profile():
    if 'user' not in session:
        return redirect('/login')
    user = session['user']
    return render_template('profile.html', user=user)

@app.route('/read_file')
def read_file():
    if 'user' not in session:
        return redirect('/login')
    user = session['user']
    if user.get('role') != 'admin':
        return '관리자만 접근 가능합니다.'
    path = user.get('secret_path', '')
    if not path:
        return '파일 경로가 없습니다.'
    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        return render_template('file_view.html', content=content, path=path)
    except:
        return '파일을 읽을 수 없습니다.'

if __name__ == '__main__':
    app.run(port=5010, debug=True)
