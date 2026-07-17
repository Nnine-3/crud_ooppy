from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

def koneksi_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="datadiri"
    )

@app.route('/', methods=['GET', 'POST'])
def index():
    db = koneksi_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM tabel_orang")
    data = cursor.fetchall()

    if request.method == "POST":
        nama = request.form['nama']
        umur = request.form['umur']
        jenis_kelamin = request.form['jenis_kelamin']
        alamat = request.form['alamat']

        sql = "INSERT INTO tabel_orang (nama, umur, jenis_kelamin, alamat) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (nama, umur, jenis_kelamin, alamat))
        db.commit()

        return redirect(url_for('index'))

    cursor.execute ("SELECT * FROM tabel_orang")
    data = cursor.fetchall()
    db.close()

    return render_template('index.html', data_orang=data, orang_edit=None)

@app.route('/persiapanedit/<int:id_orang>')
def persiapan_edit(id_orang):
    db = koneksi_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM tabel_orang")
    data = cursor.fetchall()

    cursor.execute("SELECT * FROM tabel_orang WHERE id=%s", (id_orang,))
    data_edit = cursor.fetchone()
    db.close()

    return render_template('index.html', data_orang=data, orang_edit=data_edit)

@app.route('/edit/<int:id_orang>', methods=['POST'])
def edit(id_orang):
    db = koneksi_db()
    cursor = db.cursor()

    nama = request.form['nama']
    umur = request.form['umur']
    jenis_kelamin = request.form['jenis_kelamin']
    alamat = request.form['alamat']

    sql = "UPDATE tabel_orang SET nama=%s, umur=%s, jenis_kelamin=%s, alamat=%s WHERE id=%s"
    cursor.execute(sql, (nama, umur, jenis_kelamin, alamat, id_orang))
    db.commit()
    db.close()

    return redirect(url_for('index'))

@app.route('/hapus/<int:id_orang>')
def hapus(id_orang):
    db = koneksi_db()
    cursor = db.cursor()
    sql = "DELETE FROM tabel_orang WHERE id=%s"
    cursor.execute(sql, (id_orang,))
    db.commit()
    db.close()

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
