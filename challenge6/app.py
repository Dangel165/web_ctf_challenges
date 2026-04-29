from flask import Flask, render_template, request, session, redirect
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

def read_flag():
    try:
        with open('flag.txt', 'r', encoding='utf-8') as f:
            return f.read().strip()
    except:
        return 'FLAG_NOT_FOUND'

if not os.path.exists('flag.txt'):
    with open('flag.txt', 'w', encoding='utf-8') as f:
        f.write('APS{1d0r_d1r3ct_0bj3ct_r3f}')

FLAG = read_flag()

users = {
    1: {'username': 'user1', 'email': 'user1@example.com', 'role': 'user', 'profile': '일반 사용자입니다.'},
    2: {'username': 'user2', 'email': 'user2@example.com', 'role': 'user', 'profile': '안녕하세요!'},
    3: {'username': 'user3', 'email': 'user3@example.com', 'role': 'user', 'profile': '반갑습니다.'},
    999: {'username': 'admin', 'email': 'admin@example.com', 'role': 'admin', 'profile': f'관리자 계정입니다. 비밀 정보: {FLAG}'}
}

credentials = {
    'user1': 'password1',
    'user2': 'password2',
    'user3': 'password3'
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        
        if username in credentials and credentials[username] == password:
            user_id = None
            for uid, user in users.items():
                if user['username'] == username:
                    user_id = uid
                    break
            
            session['user_id'] = user_id
            session['username'] = username
            return redirect(f'/profile?id={user_id}')
        
        return render_template('login.html', error='로그인 실패')
    
    return render_template('login.html')

@app.route('/profile')
def profile():
    if 'user_id' not in session:
        return redirect('/login')
    
    user_id = request.args.get('id', type=int)
    
    if user_id and user_id in users:
        user_data = users[user_id]
        return render_template('profile.html', user=user_data, user_id=user_id)
    
    return '사용자를 찾을 수 없습니다.'

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(port=5006, debug=True)
