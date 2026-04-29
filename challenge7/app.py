from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

if not os.path.exists('templates/internal_api'):
    os.makedirs('templates/internal_api')
    with open('templates/internal_api/flag.txt', 'w', encoding='utf-8') as f:
        f.write('APS{ssrf_1nt3rn4l_4cc3ss}')

def read_flag():
    try:
        with open('templates/internal_api/flag.txt', 'r', encoding='utf-8') as f:
            return f.read().strip()
    except:
        return 'FLAG_NOT_FOUND'

FLAG = read_flag()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/fetch', methods=['POST'])
def fetch():
    url = request.form.get('url', '')
    
    if url:
        try:
            resp = requests.get(url, timeout=5)
            content = resp.text
        except Exception as e:
            content = f'오류: {str(e)}'
        
        return render_template('result.html', content=content)
    
    return 'URL을 입력하세요.'

@app.route('/internal')
def internal():
    return FLAG

if __name__ == '__main__':
    app.run(port=5007, debug=True)
