from flask import Flask, render_template, request
import sqlite3
import os
import re

app = Flask(__name__)

if not os.path.exists('templates/hidden_db'):
    os.makedirs('templates/hidden_db')
    with open('templates/hidden_db/flag.txt', 'w', encoding='utf-8') as f:
        f.write('APS{w4f_byp4ss_sqli_m4st3r}')

def get_db():
    conn = sqlite3.connect(':memory:')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('''CREATE TABLE products (
        id INTEGER PRIMARY KEY,
        name TEXT,
        price INTEGER,
        category TEXT,
        secret TEXT
    )''')
    c.execute("INSERT INTO products VALUES (1, '노트북', 1200000, 'electronics', '')")
    c.execute("INSERT INTO products VALUES (2, '마우스', 35000, 'electronics', '')")
    c.execute("INSERT INTO products VALUES (3, '키보드', 89000, 'electronics', '')")
    c.execute('''CREATE TABLE admin_secrets (
        id INTEGER PRIMARY KEY,
        key TEXT,
        value TEXT
    )''')
    try:
        with open('templates/hidden_db/flag.txt', 'r', encoding='utf-8') as f:
            flag = f.read().strip()
    except:
        flag = 'FLAG_NOT_FOUND'
    c.execute(f"INSERT INTO admin_secrets VALUES (1, 'flag', '{flag}')")
    conn.commit()
    return conn

def waf_check(query):
    blocked = ['union', 'select', 'or', 'and', 'where', '--', '#', '/*', 'sleep', 'benchmark']
    for word in blocked:
        if word in query:
            return True
    return False

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search')
def search():
    keyword = request.args.get('q', '')
    waf_blocked = False
    results = []
    error = None

    if keyword:
        if waf_check(keyword):
            waf_blocked = True
        else:
            conn = get_db()
            query = f"SELECT * FROM products WHERE name LIKE '%{keyword}%'"
            try:
                results = conn.execute(query).fetchall()
                results = [dict(r) for r in results]
            except Exception as e:
                error = str(e)

    return render_template('search.html', keyword=keyword, results=results,
                           waf_blocked=waf_blocked, error=error)

if __name__ == '__main__':
    app.run(port=5012, debug=True)
