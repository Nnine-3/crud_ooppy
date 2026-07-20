from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:@localhost/datadiri'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Orang(db.Model):
    __tablename__ = 'tabel_orang'
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100))
    umur = db.Column(db.Integer)
    jenis_kelamin = db.Column(db.String(20))
    alamat = db.Column(db.Text)

@app.route('/', methods=['GET', 'POST'])
def index():

    if request.method == "POST":
        orang_baru = Orang(
            nama = request.form['nama'],
            umur = request.form['umur'],
            jenis_kelamin = request.form['jenis_kelamin'],
            alamat = request.form['alamat']
        )

        db.session.add(orang_baru)
        db.session.commit()

        return redirect(url_for('index'))
    
    data = Orang.query.all()
    return render_template('index.html', data_orang=data, orang_edit=None)

@app.route('/persiapanedit/<int:id_orang>')
def persiapan_edit(id_orang):

    data = Orang.query.all()
    data_edit = Orang.query.get(id_orang)

    return render_template('index.html', data_orang=data, orang_edit=data_edit)

@app.route('/edit/<int:id_orang>', methods=['POST'])
def edit(id_orang):
    orang_ubah = Orang.query.get(id_orang)

    orang_ubah.nama = request.form['nama']
    orang_ubah.umur = request.form['umur']
    orang_ubah.jenis_kelamin = request.form['jenis_kelamin']
    orang_ubah.alamat = request.form['alamat']

    db.session.commit()

    return redirect(url_for('index'))

@app.route('/hapus/<int:id_orang>')
def hapus(id_orang):
    orang_hapus = Orang.query.get(id_orang)
    db.session.delete(orang_hapus)
    db.session.commit()

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
