from flask import Flask, render_template, request
import os

app = Flask(__name__)

if not os.path.exists('templates/secure_storage'):
    os.makedirs('templates/secure_storage')
    with open('templates/secure_storage/flag.txt', 'w', encoding='utf-8') as f:
        f.write('APS{sst1_t3mpl4t3_1nj3ct10n}')

def read_flag():
    try:
        with open('templates/secure_storage/flag.txt', 'r', encoding='utf-8') as f:
            return f.read().strip()
    except:
        return 'FLAG_NOT_FOUND'

FLAG = read_flag()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/render', methods=['POST'])
def render():
    template_str = request.form.get('template', '')
    
    if template_str:
        try:
            from jinja2 import Template
            template = Template(template_str)
            result = template.render(flag=FLAG)
        except Exception as e:
            result = f'오류: {str(e)}'
        
        return render_template('result.html', result=result)
    
    return '템플릿을 입력하세요.'

if __name__ == '__main__':
    app.run(port=5009, debug=True)
