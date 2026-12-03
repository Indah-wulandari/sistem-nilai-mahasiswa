# Sistem Nilai Mahasiswa

Aplikasi web sederhana untuk mengelola data dan nilai mahasiswa. Aplikasi dibuat dengan Python dan Flask, menggunakan REST API dengan format JSON dan SQLite untuk menyimpan data.

## Identitas

- **Nama:** Indah Wulandari
- **NPM:** 2371020081
- **Kelas:** 7D Sistem Informasi
- **Program Studi:** Sistem Informasi
- **Repositori GitHub:** https://github.com/Indah-wulandari/sistem-nilai-mahasiswa
- **Video tutorial Google Drive:** TEMPEL_LINK_VIDEO_DI_SINI

> Akses video Google Drive perlu diatur ke **Siapa saja yang memiliki link / Anyone with the link** sebagai **Viewer**.

## Fitur aplikasi

- Menambah dan menampilkan data mahasiswa reguler atau beasiswa.
- Mencari mahasiswa berdasarkan nama atau NIM.
- Mengubah nama dan jenis mahasiswa, serta menghapus mahasiswa. NIM tidak diubah melalui aplikasi.
- Menambah, mengubah, dan menghapus nilai satu per satu. Nilai yang diterima berupa angka antara 0 sampai 100.
- Menghitung rata-rata, grade, dan status kelulusan secara otomatis.
- Menyimpan data mahasiswa dan nilai dalam database SQLite.
- Memberikan pesan kesalahan, misalnya saat NIM sudah terdaftar atau input tidak valid.

## Aturan penilaian

Rata-rata dihitung dengan menjumlahkan seluruh nilai, lalu membaginya dengan jumlah nilai.

| Rata-rata | Grade |
|---|---|
| 80–100 | A |
| 70 sampai kurang dari 80 | B |
| 60 sampai kurang dari 70 | C |
| 50 sampai kurang dari 60 | D |
| Kurang dari 50 | E |

- Mahasiswa **reguler** lulus jika rata-rata minimal **60**.
- Mahasiswa **beasiswa** lulus jika rata-rata minimal **75**.
- Jika belum memiliki nilai, statusnya **Belum ada nilai**.
- Penentuan grade dan status menggunakan rata-rata sebelum pembulatan tampilan.

## Struktur proyek

- `models.py` — class mahasiswa dan logika perhitungan nilai.
- `database.py` — penyimpanan dan pengambilan data SQLite.
- `app.py` — aplikasi Flask, endpoint API, dan penanganan error.
- `templates/index.html` — tampilan halaman web.
- `tests/test_app.py` — pengujian aplikasi.
- `requirements.txt` — daftar dependensi Python.
- `Dockerfile` — petunjuk pembuatan image Docker.
- `.dockerignore` dan `.gitignore` — daftar file yang diabaikan oleh Docker dan Git.

## Konsep pemrograman dan OOP

- **Encapsulation:** data nilai disimpan di dalam class `Mahasiswa` dan penambahan nilai dilakukan melalui method yang memvalidasi input.
- **Inheritance:** `MahasiswaReguler` dan `MahasiswaBeasiswa` merupakan turunan dari `Mahasiswa`.
- **Polymorphism:** kedua jenis mahasiswa memiliki method `status()` dengan batas kelulusan yang berbeda.
- **Struktur data:** nilai mahasiswa dikelola menggunakan list; dictionary dengan NIM sebagai kunci digunakan saat data mahasiswa dimuat.
- Program juga menggunakan fungsi, operator, percabangan, dan perulangan.

## Arsitektur aplikasi

Alur sederhananya adalah:

**Browser → HTTP request → API Flask → logika mahasiswa dan SQLite → respons JSON → browser.**

Browser menampilkan halaman dan mengirim permintaan. Flask memproses permintaan, menggunakan model dan database untuk mengolah data, lalu mengirimkan hasil dalam format JSON.

## Menjalankan aplikasi dengan Docker

Pastikan Docker Desktop sudah berjalan. Buka terminal di folder proyek, lalu jalankan:

```powershell
docker build -t sistem-nilai-mahasiswa .
```

Setelah build selesai, jalankan:

```powershell
docker run --rm -p 5000:5000 --name sistem-nilai -v nilai-data:/data sistem-nilai-mahasiswa
```

Buka **http://localhost:5000** di browser. Untuk menghentikan container yang berjalan di terminal tersebut, tekan **Ctrl+C**.

Volume `nilai-data` menyimpan database di luar container, sehingga data pada volume tersebut tetap tersedia ketika container dihentikan atau dihapus. Gunakan kembali volume yang sama saat menjalankan aplikasi. Data yang sebelumnya berada di container tanpa volume **tidak otomatis berpindah** ke volume ini.

Jika nama container atau port 5000 sudah digunakan, periksa container dan proses yang sedang berjalan sebelum menjalankan perintah lagi. Cadangkan data penting sebelum menghentikan atau menghapus container lama.

## Menjalankan aplikasi dengan Python

Jika ingin menjalankan tanpa Docker, pastikan Python dan pip sudah terpasang. Di PowerShell pada folder proyek:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Buka **http://localhost:5000**. Secara default, aplikasi lokal menyimpan database di `data/mahasiswa.db`. Database lokal ini terpisah dari database dalam volume Docker.

Untuk menjalankan pengujian:

```powershell
python -m unittest discover -s tests -v
```

## REST API

| Metode | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/mahasiswa` | Menampilkan daftar mahasiswa |
| POST | `/api/mahasiswa` | Menambah mahasiswa |
| GET | `/api/mahasiswa/<nim>` | Mengambil mahasiswa berdasarkan NIM |
| PUT | `/api/mahasiswa/<nim>` | Mengubah nama dan jenis mahasiswa |
| DELETE | `/api/mahasiswa/<nim>` | Menghapus mahasiswa |
| POST | `/api/mahasiswa/<nim>/nilai` | Menambah nilai |
| PUT | `/api/mahasiswa/<nim>/nilai/<id>` | Mengubah satu nilai |
| DELETE | `/api/mahasiswa/<nim>/nilai/<id>` | Menghapus satu nilai |

Respons API menggunakan JSON. Contoh respons bisa dilihat dengan membuka **http://localhost:5000/api/mahasiswa** saat aplikasi berjalan. Jika belum ada mahasiswa, hasilnya berupa `[]`.

Penanganan error menggunakan validasi dan mekanisme `try`/`except` serta handler di Flask. Contohnya, input tidak valid atau NIM duplikat mendapat respons **400**, mahasiswa yang tidak ditemukan mendapat respons **404**, dan kesalahan internal mendapat respons **500**.

## Video tutorial

Video menjelaskan struktur kode dan GitHub, konsep OOP, alur API dan penanganan error, serta proses build dan menjalankan aplikasi menggunakan Docker. Link video tersedia pada bagian **Identitas** di atas.
