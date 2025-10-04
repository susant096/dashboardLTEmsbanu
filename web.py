from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

# from flask_mysqldb import MySQL
# import mysql.connector

app = Flask(__name__)

# koneksi ke mysql 
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:@localhost/stokgudang'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db=SQLAlchemy(app)
migrate = Migrate(app, db)

class Masterbarang(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    kodebarang = db.Column(db.String(255), nullable=False)
    namabarang = db.Column(db.String(255), nullable=False)
    harga = db.Column(db.Integer, nullable=False)
    stok = db.Column(db.Integer, nullable=False)

class Mastersupplier(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    kodebarang = db.Column(db.String(255), nullable=False)
    namabarang = db.Column(db.String(255), nullable=False)
    harga = db.Column(db.Integer, nullable=False)
    stok = db.Column(db.Integer, nullable=False)

class Masterpelanggan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    kodebarang = db.Column(db.String(255), nullable=False)
    namabarang = db.Column(db.String(255), nullable=False)
    harga = db.Column(db.Integer, nullable=False)
    stok = db.Column(db.Integer, nullable=False)

# mydb = mysql.connector.connect(
#        host="localhost",
#        user="root",
#        password="",
#        database="stokgudang"    
#     )

@app.route("/")
def main():
    return render_template('index.html')

@app.route('/masterbarang')
def masterbarang():
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM masterbarang") 
    myresult = mycursor.fetchall()
    mycursor.close()
    return render_template('masterbarang.html', menu='master', submenu='barang', data=myresult)

@app.route('/formmasterbarang')
def formmasterbarang():
    return render_template('formmasterbarang.html', menu='master', submenu='barang')

@app.route('/mastersupplier')
def mastersupplier():
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM mastersupplier") 
    supplier = mycursor.fetchall()
    mycursor.close()
    return render_template('mastersupplier.html',menu='master',submenu='supplier', data=supplier)

@app.route('/masterpelanggan')
def masterpelanggan():
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM masterpelanggan LIMIT 10") 
    pelanggan = mycursor.fetchall()
    mycursor.close()
    return render_template('masterpelanggan.html',menu='master',submenu='pelanggan',data=pelanggan)

@app.route('/formpembelian')
def formpembelian():
    return render_template('formpembelian.html',menu='pembelian',submenu='form')

@app.route('/datapembelian')
def datapembelian():
    return render_template('datapembelian.html',menu='pembelian',submenu='data')

@app.route('/formpenjualan')
def formpenjualan():
    return render_template('formpenjualan.html',menu='penjualan',submenu='form')

@app.route('/datapenjualan')
def datapenjualan():
    return render_template('datapenjualan.html',menu='penjualan',submenu='data')

@app.route('/maps')
def maps():
    return render_template('maps.html')

if __name__ == "__main__":
    app.run(debug=True)