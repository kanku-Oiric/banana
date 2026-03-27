from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Fungsi untuk koneksi ke database
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    transactions = conn.execute('SELECT * FROM transactions ORDER BY tanggal DESC').fetchall()
    
    # Hitung ringkasan saldo
    pemasukan = sum(t['jumlah'] for t in transactions if t['tipe'] == 'Pemasukan')
    pengeluaran = sum(t['jumlah'] for t in transactions if t['tipe'] == 'Pengeluaran')
    saldo = pemasukan - pengeluaran
    
    conn.close()
    return render_template('index.html', transactions=transactions, saldo=saldo, pemasukan=pemasukan, pengeluaran=pengeluaran)

@app.route('/tambah', methods=('POST',))
def tambah():
    tanggal = request.form['tanggal']
    tipe = request.form['tipe']
    kategori = request.form['kategori']
    jumlah = request.form['jumlah']
    catatan = request.form['catatan']

    conn = get_db_connection()
    conn.execute('''
        INSERT INTO transactions (tanggal, tipe, kategori, jumlah, catatan)
        VALUES (?, ?, ?, ?, ?)
    ''', (tanggal, tipe, kategori, jumlah, catatan))
    conn.commit()
    conn.close()
    
    return redirect(url_for('index'))

@app.route('/hapus/<int:id>', methods=('POST',))
def hapus(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM transactions WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)