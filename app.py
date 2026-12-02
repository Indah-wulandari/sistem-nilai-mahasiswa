"""REST API dan antarmuka web sistem nilai mahasiswa."""
import os
from flask import Flask, jsonify, render_template, request
from werkzeug.exceptions import HTTPException
from models import MahasiswaReguler, MahasiswaBeasiswa
from database import DatabaseMahasiswa


def create_app(database_path=None):
    app = Flask(__name__)
    daftar = DatabaseMahasiswa(database_path or os.environ.get("DATABASE_PATH", "data/mahasiswa.db"))

    def body_json():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            raise ValueError('Body harus berupa objek JSON yang valid.')
        return data

    @app.errorhandler(ValueError)
    def invalid(exc):
        return jsonify(error=str(exc)), 400

    @app.errorhandler(HTTPException)
    def http_error(exc):
        return jsonify(error=exc.description), exc.code

    @app.errorhandler(Exception)
    def unexpected(exc):
        app.logger.exception('Kesalahan server: %s', exc)
        return jsonify(error='Terjadi kesalahan internal server.'), 500

    @app.get('/')
    def index():
        return render_template('index.html')

    def serialisasi(m):
        data = m.to_dict()
        data['detail_nilai'] = daftar.detail_nilai(m.nim)
        return data

    @app.get('/api/mahasiswa')
    def semua():
        return jsonify([serialisasi(m) for m in daftar.semua()])

    @app.post('/api/mahasiswa')
    def tambah():
        data = body_json()
        jenis = data.get('jenis')
        kelas = {'reguler': MahasiswaReguler, 'beasiswa': MahasiswaBeasiswa}.get(jenis) if isinstance(jenis, str) else None
        if kelas is None:
            raise ValueError('Jenis harus reguler atau beasiswa.')
        m = kelas(data.get('nama'), data.get('nim'))
        daftar.tambah(m)
        return jsonify(serialisasi(m)), 201

    @app.get('/api/mahasiswa/<nim>')
    def cari(nim):
        m = daftar.cari(nim)
        if m is None: return jsonify(error='Mahasiswa tidak ditemukan.'), 404
        return jsonify(serialisasi(m))

    @app.put('/api/mahasiswa/<nim>')
    def ubah(nim):
        if daftar.cari(nim) is None:
            return jsonify(error='Mahasiswa tidak ditemukan.'), 404
        data = body_json()
        jenis = data.get('jenis')
        kelas = {'reguler': MahasiswaReguler, 'beasiswa': MahasiswaBeasiswa}.get(jenis) if isinstance(jenis, str) else None
        if kelas is None:
            raise ValueError('Jenis harus reguler atau beasiswa.')
        mahasiswa = kelas(data.get('nama'), nim)
        if not daftar.ubah(nim, mahasiswa):
            return jsonify(error='Mahasiswa tidak ditemukan.'), 404
        m = daftar.cari(nim)
        if m is None: return jsonify(error='Mahasiswa tidak ditemukan.'), 404
        return jsonify(serialisasi(m))

    @app.post('/api/mahasiswa/<nim>/nilai')
    def tambah_nilai(nim):
        m = daftar.cari(nim)
        if m is None: return jsonify(error='Mahasiswa tidak ditemukan.'), 404
        m = daftar.tambah_nilai(nim, body_json().get('nilai'))
        if m is None: return jsonify(error='Mahasiswa tidak ditemukan.'), 404
        return jsonify(serialisasi(m))

    @app.put('/api/mahasiswa/<nim>/nilai/<int:id_nilai>')
    def ubah_nilai(nim, id_nilai):
        if not daftar.ubah_nilai(nim, id_nilai, body_json().get('nilai')):
            return jsonify(error='Mahasiswa atau nilai tidak ditemukan.'), 404
        m = daftar.cari(nim)
        if m is None: return jsonify(error='Mahasiswa tidak ditemukan.'), 404
        return jsonify(serialisasi(m))

    @app.delete('/api/mahasiswa/<nim>/nilai/<int:id_nilai>')
    def hapus_nilai(nim, id_nilai):
        if not daftar.hapus_nilai(nim, id_nilai):
            return jsonify(error='Mahasiswa atau nilai tidak ditemukan.'), 404
        m = daftar.cari(nim)
        if m is None: return jsonify(error='Mahasiswa tidak ditemukan.'), 404
        return jsonify(serialisasi(m))

    @app.delete('/api/mahasiswa/<nim>')
    def hapus(nim):
        if not daftar.hapus(nim): return jsonify(error='Mahasiswa tidak ditemukan.'), 404
        return jsonify(pesan='Mahasiswa berhasil dihapus.')

    return app


app = create_app()
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
