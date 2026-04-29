from flask import Flask, render_template, request, make_response
import jwt
import datetime
import os

app = Flask(__name__)
SECRET_KEY = 'weak_secret_key_12345'

if not os.path.exists('templates/admin_data'):
    os.makedirs('templates/admin_data')
    with open('templates/admin_data/flag.txt', 'w', encoding='utf-8') as f:
        f.write('APS{jwt_f0rg3ry_m4st3r}')

def read_flag():
    try:
        with open('templates/admin_data/flag.txt', 'r', encoding='utf-8') as f:
            return f.read().strip()
    except:
        return 'FLAG_NOT_FOUND'

FLAG = read_flag()

@app.route('/')
def index():
    token = request.cookies.get('auth_token')
    user_role = 'guest'
    
    if token:
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
            user_role = payload.get('role', 'guest')
        except:
            pass
    
    return render_template('index.html', role=user_role)

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    
    payload = {
        'username': username,
        'role': 'user',
        'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=1)
    }
    
    token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')
    
    resp = make_response(render_template('success.html'))
    resp.set_cookie('auth_token', token)
    return resp

@app.route('/admin')
def admin():
    token = request.cookies.get('auth_token')
    
    if not token:
        return '인증 필요'
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        if payload.get('role') == 'admin':
            return render_template('admin.html', flag=FLAG)
    except:
        pass
    
    return '권한 없음'

if __name__ == '__main__':
    app.run(port=5004, debug=True)
