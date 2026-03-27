import sqlite3

connection = sqlite3.connect('database.db')

# Membuat tabel transaksi
connection.executescript('''
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tanggal TEXT NOT NULL,
        tipe TEXT NOT NULL,
        kategori TEXT NOT NULL,
        jumlah REAL NOT NULL,
        catatan TEXT
    );
''')

connection.commit()
connection.close()
print("Database berhasil diinisialisasi!")