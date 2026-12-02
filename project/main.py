import sqlite3

connection = sqlite3.connect('db_reservasi_hotel.sqlite')
cursor = connection.cursor()

# Hapus tabel jika sudah ada (hapus tabel child terlebih dahulu)
cursor.execute("DROP TABLE IF EXISTS kamar;")
cursor.execute("DROP TABLE IF EXISTS jenis_kamar;")

# 1. Buat tabel jenis_kamar
cursor.execute("""
CREATE TABLE jenis_kamar (
    id_jenis_kamar INTEGER PRIMARY KEY AUTOINCREMENT UNIQUE NOT NULL,
    nama_jenis TEXT,
    harga_per_malam INTEGER,
    kapasitas INTEGER,
    fasilitas TEXT
);
""")

# 2. Buat tabel kamar (berelasi dengan jenis_kamar)
cursor.execute("""
CREATE TABLE kamar (
    id_kamar INTEGER PRIMARY KEY AUTOINCREMENT UNIQUE NOT NULL,
    id_jenis_kamar INTEGER,
    nomor_kamar TEXT,
    lantai INTEGER,
    status_kamar TEXT,
    FOREIGN KEY (id_jenis_kamar) REFERENCES jenis_kamar(id_jenis_kamar)
);
""")

# Data contoh untuk tabel jenis_kamar
daftar_jenis_kamar = [
    ("Standard", 350000, 2, "AC, TV, WiFi"),
    ("Superior", 450000, 2, "AC, TV, WiFi, Air Panas"),
    ("Deluxe", 600000, 2, "AC, Smart TV, WiFi, Sarapan"),
    ("Family Room", 850000, 4, "AC, Smart TV, WiFi, Sarapan, Kulkas"),
    ("Executive Suite", 1250000, 2, "AC, Smart TV, WiFi, Sarapan, Bathtub, Ruang Tamu")
]

for jk in daftar_jenis_kamar:
    cursor.execute(
        "INSERT INTO jenis_kamar (nama_jenis, harga_per_malam, kapasitas, fasilitas) VALUES (?, ?, ?, ?)",
        jk
    )

# Data contoh untuk tabel kamar
daftar_kamar = [
    (1, "101", 1, "Tersedia"),
    (1, "102", 1, "Terisi"),
    (2, "103", 1, "Tersedia"),
    (2, "201", 2, "Tersedia"),
    (3, "202", 2, "Terisi"),
    (3, "203", 2, "Perbaikan"),
    (4, "301", 3, "Tersedia"),
    (4, "302", 3, "Terisi"),
    (5, "401", 4, "Tersedia"),
    (5, "402", 4, "Tersedia")
]

for k in daftar_kamar:
    cursor.execute(
        "INSERT INTO kamar (id_jenis_kamar, nomor_kamar, lantai, status_kamar) VALUES (?, ?, ?, ?)",
        k
    )

connection.commit()

print("=== 1. DATA TABEL JENIS KAMAR ===")
cursor.execute("SELECT * FROM jenis_kamar")
print(cursor.fetchall())

print("\n=== 2. DATA TABEL KAMAR ===")
cursor.execute("SELECT * FROM kamar")
print(cursor.fetchall())

print("\n=== 3. HASIL QUERY RELASI (INNER JOIN) ===")
cursor.execute("""
SELECT 
    kamar.id_kamar,
    kamar.nomor_kamar,
    jenis_kamar.nama_jenis,
    jenis_kamar.harga_per_malam,
    kamar.lantai,
    kamar.status_kamar
FROM kamar
INNER JOIN jenis_kamar ON kamar.id_jenis_kamar = jenis_kamar.id_jenis_kamar
""")
hasil_join = cursor.fetchall()
for baris in hasil_join:
    print(baris)

connection.close()