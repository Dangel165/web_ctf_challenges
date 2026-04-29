from flask import Flask, render_template, request, send_file
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/download')
def download():
    filename = request.args.get('file', '')
    if filename:
        try:
            return send_file(filename, as_attachment=True)
        except:
            return '파일을 찾을 수 없습니다.'
    return '파일명을 지정하세요.'

if __name__ == '__main__':
    os.makedirs('Python', exist_ok=True)
    with open('Python/secret.txt', 'w') as f:
        f.write('APS{p4th_tr4v3rs4l_vuln}')
    app.run(port=5003, debug=True)
