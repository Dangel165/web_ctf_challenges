from flask import Flask, render_template, request
from lxml import etree 
import os

app = Flask(__name__)


FLAG_PATH = 'templates/confidential_data/flag.txt'

if not os.path.exists('templates/confidential_data'):
    os.makedirs('templates/confidential_data')
    with open(FLAG_PATH, 'w', encoding='utf-8') as f:
        f.write('Wooseok{xxe_3xt3rn4l_3nt1ty}')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/parse', methods=['POST'])
def parse():
    xml_data = request.form.get('xml', '')
    
    if xml_data:
        try:
            parser = etree.XMLParser(
                resolve_entities=True,      
                no_network=False,         
                dtd_validation=False,       
                load_dtd=True              
            )
            
            
            root = etree.fromstring(xml_data.encode('utf-8'), parser=parser)
            
            result = f'파싱 성공: {root.tag}'
            for child in root:
                result += f'\n{child.tag}: {child.text}'
                
        except Exception as e:
            result = f'오류: {str(e)}'
        
        return render_template('result.html', result=result)
    
    return 'XML 데이터를 입력하세요.'

if __name__ == '__main__':
    app.run(port=5008, debug=True)