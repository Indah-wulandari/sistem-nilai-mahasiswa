# Sistem Nilai Mahasiswa

Aplikasi Python dan Flask dengan antarmuka web dan REST API JSON. Data hanya disimpan sementara di memori dan akan hilang saat aplikasi atau container dimulai ulang. Proyek demonstrasi ini berjalan pada satu proses, bukan database.

## Identitas dan pengumpulan (isi sendiri)
- Nama:Indah Wulandari
- NIM:2371020081
- Kelas:7D Sistem Informasi
- Tautan repositori GitHub publik: …
- Tautan video Google Drive: … (aktifkan **Anyone with the link / Viewer**)

## Fitur dan aturan
Tambah mahasiswa dengan NIM unik dan jenis reguler/beasiswa, tambah nilai 0–100, tampilkan, cari berdasarkan NIM, dan hapus mahasiswa. NIM berupa teks tidak kosong tanpa garis miring. Rata-rata = jumlah nilai / banyak nilai. Grade: A ≥ 80, B ≥ 70, C ≥ 60, D ≥ 50, E < 50; rentang ini asumsi karena soal tidak menetapkannya. Lulus reguler ≥ 60 dan beasiswa ≥ 75. Sebelum ada nilai, grade dan rata-rata `null` serta status `Belum ada nilai`. Perhitungan grade dan kelulusan menggunakan rata-rata asli, bukan angka tampilan yang dibulatkan dua desimal.

## Struktur
- `models.py`: class dan logika bisnis.
- `app.py`: REST API, validasi dan penanganan kesalahan.
- `templates/index.html`: antarmuka web.
- `tests/test_app.py`: pengujian otomatis.
- `requirements.txt`, `Dockerfile`, `.dockerignore`: dependensi dan container.

## Menjalankan lokal
Persyaratan Python 3.10+ dan pip. Dari folder proyek:
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS; Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```
Buka http://localhost:5000. Jalankan tes: `python -m unittest discover -s tests -v`.

## Docker
Pasang Docker dan jalankan daemon, lalu dari folder proyek:
```bash
docker build -t sistem-nilai-mahasiswa .
docker run --rm -p 5000:5000 --name sistem-nilai sistem-nilai-mahasiswa
```
Buka http://localhost:5000. Hentikan dengan Ctrl+C. Jika port sudah digunakan, gunakan `-p 8080:5000` dan buka port 8080. Compose tidak diperlukan karena hanya satu layanan.

## REST API
| Metode | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/mahasiswa` | Daftar mahasiswa |
| POST | `/api/mahasiswa` | Tambah mahasiswa |
| GET | `/api/mahasiswa/<nim>` | Cari berdasarkan NIM tepat |
| POST | `/api/mahasiswa/<nim>/nilai` | Tambah nilai |
| DELETE | `/api/mahasiswa/<nim>` | Hapus mahasiswa |

Contoh perintah curl:
```bash
curl -X POST http://localhost:5000/api/mahasiswa -H 'Content-Type: application/json' -d '{"nama":"Ani","nim":"001","jenis":"beasiswa"}'
curl -X POST http://localhost:5000/api/mahasiswa/001/nilai -H 'Content-Type: application/json' -d '{"nilai":75}'
curl http://localhost:5000/api/mahasiswa/001
curl -X DELETE http://localhost:5000/api/mahasiswa/001
```
Contoh respons setelah menambah nilai: `{"nama":"Ani","nim":"001","jenis":"beasiswa","nilai":[75],"rata_rata":75.0,"grade":"B","status":"Lulus"}`. Urutan field tidak dijamin.

Status HTTP: 201 untuk tambah mahasiswa, 200 untuk operasi berhasil lainnya, 400 untuk input tidak valid atau NIM duplikat, 404 jika mahasiswa tidak ditemukan, 500 untuk kesalahan internal. Error berformat `{"error":"..."}`. Untuk simulasi, kirim `{"nilai":101}` ke endpoint nilai dan tunjukkan respons 400.

## Konsep pemrograman
- **Encapsulation:** `Mahasiswa` memiliki atribut private, property nama/NIM yang tervalidasi dan getter nilai yang mengembalikan salinan. Nilai ditambah melalui method tervalidasi.
- **Inheritance:** `MahasiswaReguler` dan `MahasiswaBeasiswa` mewarisi `Mahasiswa`.
- **Polymorphism:** masing-masing mengimplementasikan `status()` dengan ambang berbeda; `to_dict()` memanggil implementasi yang sesuai.
- **Struktur data:** `DaftarMahasiswa` menggunakan dictionary berkunci NIM, setiap mahasiswa memiliki list nilai. Fungsi, operator, percabangan dan perulangan digunakan di aplikasi.
- **Arsitektur:** browser → request HTTP → Flask → objek dan dictionary → respons JSON → browser. Error ditangani melalui validasi, handler `ValueError`, HTTP exception dan kesalahan tak terduga.

## GitHub: minimal 5 commit
Buat repositori **publik** bernama `sistem-nilai-mahasiswa` di akun Anda, lalu buat commit bertahap sesuai pekerjaan yang Anda pahami. Contoh dari folder proyek (jangan add semua file sekaligus):
```bash
git init
git add models.py
git commit -m "feat: buat model mahasiswa dan logika nilai"
git add app.py requirements.txt
git commit -m "feat: tambahkan REST API mahasiswa"
git add templates/index.html
git commit -m "feat: tambahkan antarmuka web"
git add tests/test_app.py
git commit -m "test: uji model dan endpoint API"
git add Dockerfile .dockerignore .gitignore README.md
git commit -m "docs: lengkapi Docker dan panduan proyek"
git branch -M main
git remote add origin URL_REPOSITORI_GITHUB_ANDA
git push -u origin main
```
Ganti URL dengan URL repositori Anda. Perintah ini tidak otomatis membuat repositori GitHub. Isi identitas dan tautan setelah tersedia, lalu commit perubahan tersebut.

## Panduan video demonstrasi (10–15 menit)
Rekam layar minimal 720p dengan suara jelas; facecam disarankan. Jelaskan menggunakan bahasa sendiri dan demonstrasikan langsung:
1. **Pembukaan (±1 menit):** nama, NIM, kelas, tujuan aplikasi.
2. **Kode dan GitHub (±4–5 menit):** struktur repositori, riwayat ≥5 commit, dictionary, list, fungsi, percabangan, dan konsep OOP di `models.py`.
3. **Arsitektur dan error (±3–4 menit):** alur browser → API → model → JSON; demonstrasikan nilai 101 atau NIM duplikat (400) dan NIM tidak ditemukan (404).
4. **Docker dan aplikasi (±3–4 menit):** jelaskan Dockerfile, jalankan `docker build` dan `docker run` di terminal, buka aplikasi lalu tambah mahasiswa reguler dan beasiswa, nilai, cari dan hapus.
5. Unggah video ke Google Drive, aktifkan akses siapa saja yang memiliki link sebagai Viewer, isi tautan di README dan kumpulkan melalui LMS/formulir sesuai arahan dosen.
