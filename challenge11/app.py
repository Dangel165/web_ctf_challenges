from flask import Flask, render_template, request, make_response, redirect
import jwt
import json
import os
import base64

app = Flask(__name__)

if not os.path.exists('templates/secret_room'):
    os.makedirs('templates/secret_room')
    with open('templates/secret_room/flag.txt', 'w', encoding='utf-8') as f:
        f.write('APS{jwt_4lg_n0n3_byp4ss_pwn3d}')

def read_flag():
    try:
        with open('templates/secret_room/flag.txt', 'r', encoding='utf-8') as f:
            return f.read().strip()
    except:
        return 'FLAG_NOT_FOUND'

FLAG = read_flag()

RS256_PUBLIC_KEY = "fake_public_key_for_demo"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username', 'guest')
    payload = {
        'username': username,
        'role': 'user',
        'level': 1
    }
    token = jwt.encode(payload, 'HS256_secret_key', algorithm='HS256')
    resp = make_response(redirect('/dashboard'))
    resp.set_cookie('token', token)
    return resp

@app.route('/dashboard')
def dashboard():
    token = request.cookies.get('token', '')
    if not token:
        return redirect('/')
    try:
        header = json.loads(base64.b64decode(token.split('.')[0] + '==').decode())
        alg = header.get('alg', 'HS256')

        if alg == 'none' or alg == 'None' or alg == 'NONE':
            parts = token.split('.')
            payload_data = json.loads(base64.b64decode(parts[1] + '==').decode())
        else:
            payload_data = jwt.decode(token, 'HS256_secret_key', algorithms=['HS256'])

        role = payload_data.get('role', 'user')
        username = payload_data.get('username', 'guest')
        return render_template('dashboard.html', role=role, username=username, flag=FLAG if role == 'admin' else None)
    except Exception as e:
        return render_template('index.html', error=f'토큰 오류: {str(e)}')

if __name__ == '__main__':
    app.run(port=5011, debug=True)
