import unittest
import tempfile
from pathlib import Path
from app import create_app
from models import MahasiswaReguler, MahasiswaBeasiswa

class ModelTest(unittest.TestCase):
    def test_polymorphism_and_boundaries(self):
        for cls, expected in [(MahasiswaReguler, 'Lulus'), (MahasiswaBeasiswa, 'Tidak lulus')]:
            m = cls('Ani', '001')
            self.assertEqual(m.status(), 'Belum ada nilai')
            m.tambah_nilai(60)
            self.assertEqual(m.grade(), 'C')
            self.assertEqual(m.status(), expected)
            m.nilai.append(100)
            self.assertEqual(m.nilai, [60])
        m = MahasiswaBeasiswa('Budi', '002'); m.tambah_nilai(75)
        self.assertEqual(m.status(), 'Lulus')

    def test_invalid_values(self):
        m = MahasiswaReguler('Ani', '1')
        for v in [-1, 101, True, '50', None, float('nan')]:
            with self.subTest(v=v), self.assertRaises(ValueError): m.tambah_nilai(v)

class ApiTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = str(Path(self.temp.name) / 'test.db')
        self.client = create_app(self.path).test_client()

    def test_persistence(self):
        self.client.post('/api/mahasiswa', json={'nama':'Ani','nim':'01','jenis':'beasiswa'})
        self.client.post('/api/mahasiswa/01/nilai', json={'nilai':80})
        client_baru = create_app(self.path).test_client()
        self.assertEqual(client_baru.get('/api/mahasiswa/01').json['nilai'], [80])
        self.assertEqual(client_baru.delete('/api/mahasiswa/01').status_code, 200)
        import sqlite3
        with sqlite3.connect(self.path) as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM nilai').fetchone()[0], 0)
    def test_workflow(self):
        c = self.client
        self.assertEqual(c.post('/api/mahasiswa', json={'nama':'Ani','nim':'001','jenis':'reguler'}).status_code, 201)
        self.assertEqual(c.post('/api/mahasiswa', json={'nama':'Ani','nim':'001','jenis':'reguler'}).status_code, 400)
        self.assertEqual(c.post('/api/mahasiswa/001/nilai', json={'nilai':80}).status_code, 200)
        self.assertEqual(c.get('/api/mahasiswa/001').json['grade'], 'A')
        self.assertEqual(len(c.get('/api/mahasiswa').json), 1)
        self.assertEqual(c.delete('/api/mahasiswa/001').status_code, 200)
        self.assertEqual(c.get('/api/mahasiswa/001').status_code, 404)
    def test_update(self):
        c = self.client
        c.post('/api/mahasiswa', json={'nama':'Ani','nim':'001','jenis':'reguler'})
        c.post('/api/mahasiswa/001/nilai', json={'nilai':70})
        result = c.put('/api/mahasiswa/001', json={'nama':'Ani Baru','jenis':'beasiswa'})
        self.assertEqual(result.status_code, 200)
        self.assertEqual(result.json['nama'], 'Ani Baru')
        self.assertEqual(result.json['nilai'], [70])
        self.assertEqual(result.json['status'], 'Tidak lulus')
        self.assertEqual(c.put('/api/mahasiswa/001', json={'nama':'','jenis':'reguler'}).status_code, 400)
        self.assertEqual(c.put('/api/mahasiswa/none', json={'nama':'A','jenis':'reguler'}).status_code, 404)

    def test_nilai_rata_grade_dan_kategori(self):
        c = self.client
        for jenis in ('reguler', 'beasiswa'):
            nim = '01' if jenis == 'reguler' else '02'
            self.assertEqual(c.post('/api/mahasiswa', json={'nama':'Putri','nim':nim,'jenis':jenis}).status_code, 201)
            for nilai in (60, 80):
                self.assertEqual(c.post('/api/mahasiswa/'+nim+'/nilai', json={'nilai':nilai}).status_code, 200)
            m = c.get('/api/mahasiswa/'+nim).json
            self.assertEqual(m['nilai'], [60, 80])
            self.assertEqual(m['rata_rata'], 70)
            self.assertEqual(m['grade'], 'B')
            self.assertEqual(m['status'], 'Lulus' if jenis == 'reguler' else 'Tidak lulus')

    def test_ubah_dan_hapus_nilai(self):
        c = self.client
        c.post('/api/mahasiswa', json={'nama':'Ani','nim':'1','jenis':'beasiswa'})
        data = c.post('/api/mahasiswa/1/nilai', json={'nilai':60}).json
        id_nilai = data['detail_nilai'][0]['id']
        url = f'/api/mahasiswa/1/nilai/{id_nilai}'
        self.assertEqual(c.put(url, json={'nilai':101}).status_code, 400)
        data = c.put(url, json={'nilai':80}).json
        self.assertEqual((data['rata_rata'], data['grade'], data['status']), (80, 'A', 'Lulus'))
        self.assertEqual(c.put(f'/api/mahasiswa/other/nilai/{id_nilai}', json={'nilai':10}).status_code, 404)
        data = c.delete(url).json
        self.assertEqual(data['nilai'], [])
        self.assertIsNone(data['rata_rata'])
        self.assertEqual(data['status'], 'Belum ada nilai')
        self.assertEqual(c.delete(url).status_code, 404)

    def test_errors(self):
        c = self.client
        for body in [{}, {'nama':'','nim':'1','jenis':'reguler'}, {'nama':'A','nim':'1','jenis':[]}]:
            self.assertEqual(c.post('/api/mahasiswa', json=body).status_code, 400)
        self.assertEqual(c.post('/api/mahasiswa', data='not json', content_type='application/json').status_code, 400)
        self.assertEqual(c.post('/api/mahasiswa/missing/nilai', json={'nilai':50}).status_code, 404)
        c.post('/api/mahasiswa', json={'nama':'A','nim':'1','jenis':'beasiswa'})
        for v in [-1, 101, True, '50', None]:
            self.assertEqual(c.post('/api/mahasiswa/1/nilai', json={'nilai':v}).status_code, 400)

if __name__ == '__main__': unittest.main()
