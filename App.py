from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB_NAME = "applications.db"


def get_db_connection():
    """DB에 연결하고, 조회 결과를 dict처럼 다룰 수 있게 설정"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """앱이 처음 켜질 때 테이블이 없으면 만들어줌"""
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT NOT NULL,
            position TEXT,
            applied_date TEXT,
            deadline TEXT,
            status TEXT DEFAULT '서류',
            memo TEXT
        )
    ''')
    conn.commit()
    conn.close()


@app.route('/')
def index():
    """[READ] 전체 지원현황 목록 보여주기"""
    conn = get_db_connection()
    applications = conn.execute(
        'SELECT * FROM applications ORDER BY deadline ASC'
    ).fetchall()
    conn.close()
    return render_template('index.html', applications=applications)


@app.route('/add', methods=['GET', 'POST'])
def add():
    """[CREATE] 새 지원 기업 추가"""
    if request.method == 'POST':
        conn = get_db_connection()
        conn.execute(
            '''INSERT INTO applications
               (company_name, position, applied_date, deadline, status, memo)
               VALUES (?, ?, ?, ?, ?, ?)''',
            (
                request.form['company_name'],
                request.form['position'],
                request.form['applied_date'],
                request.form['deadline'],
                request.form['status'],
                request.form['memo'],
            )
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    return render_template('add.html')


@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    """[UPDATE] 기존 지원 정보 수정"""
    conn = get_db_connection()

    if request.method == 'POST':
        conn.execute(
            '''UPDATE applications
               SET company_name=?, position=?, applied_date=?, deadline=?, status=?, memo=?
               WHERE id=?''',
            (
                request.form['company_name'],
                request.form['position'],
                request.form['applied_date'],
                request.form['deadline'],
                request.form['status'],
                request.form['memo'],
                id,
            )
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    application = conn.execute(
        'SELECT * FROM applications WHERE id = ?', (id,)
    ).fetchone()
    conn.close()
    return render_template('edit.html', application=application)


@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    """[DELETE] 지원 정보 삭제"""
    conn = get_db_connection()
    conn.execute('DELETE FROM applications WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))


if __name__ == '__main__':
    init_db()
    app.run(debug=True)