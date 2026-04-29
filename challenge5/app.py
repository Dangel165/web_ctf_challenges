from flask import Flask, render_template, request
import subprocess
import os

app = Flask(__name__)

if not os.path.exists('flag.txt'):
    with open('flag.txt', 'w', encoding='utf-8') as f:
        f.write('APS{c0mm4nd_1nj3ct10n_pwn3d}')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ping', methods=['POST'])
def ping():
    host = request.form.get('host', '')
    
    if host:
        try:
            result = subprocess.check_output(f'ping -n 1 {host}', shell=True, stderr=subprocess.STDOUT, timeout=5)
            output = result.decode('cp949', errors='ignore')
        except subprocess.TimeoutExpired:
            output = '시간 초과'
        except Exception as e:
            output = str(e)
        
        return render_template('result.html', output=output)
    
    return '호스트를 입력하세요.'

if __name__ == '__main__':
    app.run(port=5005, debug=True)
