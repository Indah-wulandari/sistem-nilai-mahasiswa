"""Model dan logika bisnis sistem nilai mahasiswa."""
from math import isfinite


class Mahasiswa:
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim
        self.__nilai = []

    @property
    def nama(self):
        return self.__nama

    @nama.setter
    def nama(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError('Nama wajib berupa teks dan tidak boleh kosong.')
        self.__nama = value.strip()

    @property
    def nim(self):
        return self.__nim

    @nim.setter
    def nim(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError('NIM wajib berupa teks dan tidak boleh kosong.')
        if '/' in value or '\\' in value or value.strip() in ('.', '..'):
            raise ValueError('NIM tidak boleh mengandung garis miring atau berupa titik.')
        self.__nim = value.strip()

    @property
    def nilai(self):
        return self.__nilai.copy()  # salinan agar data internal tidak dapat diubah langsung

    def tambah_nilai(self, nilai):
        if isinstance(nilai, bool) or not isinstance(nilai, (int, float)) or not isfinite(nilai) or not 0 <= nilai <= 100:
            raise ValueError('Nilai harus berupa angka antara 0 dan 100.')
        self.__nilai.append(nilai)

    def rata_rata(self):
        return sum(self.__nilai) / len(self.__nilai) if self.__nilai else None

    def grade(self):
        rata = self.rata_rata()
        if rata is None: return None
        if rata >= 80: return 'A'
        if rata >= 70: return 'B'
        if rata >= 60: return 'C'
        if rata >= 50: return 'D'
        return 'E'

    def status(self):
        raise NotImplementedError('Gunakan jenis mahasiswa yang spesifik.')

    def to_dict(self):
        rata = self.rata_rata()
        return {'nama': self.nama, 'nim': self.nim, 'jenis': self.jenis,
                'nilai': self.nilai, 'rata_rata': round(rata, 2) if rata is not None else None,
                'grade': self.grade(), 'status': self.status()}


class MahasiswaReguler(Mahasiswa):
    jenis = 'reguler'
    def status(self):
        rata = self.rata_rata()
        return 'Belum ada nilai' if rata is None else ('Lulus' if rata >= 60 else 'Tidak lulus')


class MahasiswaBeasiswa(Mahasiswa):
    jenis = 'beasiswa'
    def status(self):
        rata = self.rata_rata()
        return 'Belum ada nilai' if rata is None else ('Lulus' if rata >= 75 else 'Tidak lulus')


class DaftarMahasiswa:
    def __init__(self):
        self.__data = {}  # dictionary dengan NIM sebagai kunci

    def tambah(self, mahasiswa):
        if mahasiswa.nim in self.__data:
            raise ValueError('NIM sudah terdaftar.')
        self.__data[mahasiswa.nim] = mahasiswa

    def cari(self, nim):
        return self.__data.get(nim)

    def hapus(self, nim):
        return self.__data.pop(nim, None)

    def semua(self):
        return list(self.__data.values())
