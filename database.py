"""Penyimpanan SQLite untuk mahasiswa dan nilai."""
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from models import DaftarMahasiswa, MahasiswaReguler, MahasiswaBeasiswa


class DatabaseMahasiswa:
    def __init__(self, path):
        self.path = str(path)
        Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        with self.koneksi() as db:
            db.executescript('''
                CREATE TABLE IF NOT EXISTS mahasiswa (
                    nim TEXT PRIMARY KEY,
                    nama TEXT NOT NULL,
                    jenis TEXT NOT NULL CHECK(jenis IN ('reguler', 'beasiswa'))
                );
                CREATE TABLE IF NOT EXISTS nilai (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nim TEXT NOT NULL REFERENCES mahasiswa(nim) ON DELETE CASCADE,
                    nilai REAL NOT NULL CHECK(nilai >= 0 AND nilai <= 100)
                );
                CREATE INDEX IF NOT EXISTS idx_nilai_nim ON nilai(nim);
            ''')

    @contextmanager
    def koneksi(self):
        db = sqlite3.connect(self.path, timeout=10)
        db.row_factory = sqlite3.Row
        db.execute('PRAGMA foreign_keys = ON')
        try:
            with db:
                yield db
        finally:
            db.close()

    @staticmethod
    def _objek(row, nilai):
        kelas = MahasiswaReguler if row['jenis'] == 'reguler' else MahasiswaBeasiswa
        m = kelas(row['nama'], row['nim'])
        for angka in nilai:
            m.tambah_nilai(angka)
        return m

    def semua(self):
        # Dictionary NIM tetap digunakan sebagai struktur data saat memuat objek.
        daftar = DaftarMahasiswa()
        with self.koneksi() as db:
            for row in db.execute('SELECT nim, nama, jenis FROM mahasiswa ORDER BY rowid'):
                daftar.tambah(self._objek(row, []))
            for row in db.execute('SELECT nim, nilai FROM nilai ORDER BY id'):
                daftar.cari(row['nim']).tambah_nilai(row['nilai'])
        return daftar.semua()

    def cari(self, nim):
        with self.koneksi() as db:
            row = db.execute('SELECT nim, nama, jenis FROM mahasiswa WHERE nim = ?', (nim,)).fetchone()
            if row is None:
                return None
            nilai = [r['nilai'] for r in db.execute('SELECT nilai FROM nilai WHERE nim = ? ORDER BY id', (nim,))]
            return self._objek(row, nilai)

    def tambah(self, mahasiswa):
        try:
            with self.koneksi() as db:
                db.execute('INSERT INTO mahasiswa (nim, nama, jenis) VALUES (?, ?, ?)',
                           (mahasiswa.nim, mahasiswa.nama, mahasiswa.jenis))
        except sqlite3.IntegrityError as exc:
            raise ValueError('NIM/NPM sudah terdaftar. Gunakan NIM/NPM yang berbeda.') from exc

    def ubah(self, nim, mahasiswa):
        try:
            with self.koneksi() as db:
                hasil = db.execute('UPDATE mahasiswa SET nama = ?, jenis = ? WHERE nim = ?',
                                   (mahasiswa.nama, mahasiswa.jenis, nim))
                return hasil.rowcount > 0
        except sqlite3.IntegrityError as exc:
            raise ValueError('Data mahasiswa tidak valid.') from exc

    def tambah_nilai(self, nim, nilai):
        # Validasi dilakukan model OOP sebelum data ditulis.
        m = self.cari(nim)
        if m is None:
            return None
        m.tambah_nilai(nilai)
        try:
            with self.koneksi() as db:
                db.execute('INSERT INTO nilai (nim, nilai) VALUES (?, ?)', (nim, nilai))
        except sqlite3.IntegrityError:
            # Mahasiswa mungkin telah dihapus oleh permintaan lain.
            if self.cari(nim) is None:
                return None
            raise
        return self.cari(nim)

    def detail_nilai(self, nim):
        with self.koneksi() as db:
            return [dict(row) for row in db.execute('SELECT id, nilai FROM nilai WHERE nim = ? ORDER BY id', (nim,))]

    def ubah_nilai(self, nim, id_nilai, nilai):
        mahasiswa = self.cari(nim)
        if mahasiswa is None:
            return False
        mahasiswa.tambah_nilai(nilai)  # validasi rentang dan tipe
        with self.koneksi() as db:
            return db.execute('UPDATE nilai SET nilai = ? WHERE id = ? AND nim = ?', (nilai, id_nilai, nim)).rowcount > 0

    def hapus_nilai(self, nim, id_nilai):
        with self.koneksi() as db:
            return db.execute('DELETE FROM nilai WHERE id = ? AND nim = ?', (id_nilai, nim)).rowcount > 0

    def hapus(self, nim):
        with self.koneksi() as db:
            return db.execute('DELETE FROM mahasiswa WHERE nim = ?', (nim,)).rowcount > 0
