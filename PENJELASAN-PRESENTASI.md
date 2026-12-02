# Panduan menjelaskan Sistem Nilai Mahasiswa

Gunakan kata-kata sendiri dan pahami programnya; ini kerangka penjelasan, bukan sesuatu yang wajib dibaca persis.

## Gambaran aplikasi
"Aplikasi ini mengelola data dan nilai mahasiswa melalui browser. CRUD mahasiswa terdiri dari Create, Read, Update, dan Delete. Data disimpan menggunakan SQLite sehingga tetap ada setelah aplikasi dimulai ulang."

## Demonstrasi CRUD
1. **Create:** Isi nama, NIM, dan jenis, lalu klik Tambah mahasiswa. Tambahkan nilai melalui kolom nilai. API menerima POST `/api/mahasiswa` dan POST `/api/mahasiswa/<nim>/nilai`.
2. **Read:** Data muncul dalam daftar. Cari dengan mengetik NIM pada kolom pencarian. API juga menyediakan GET `/api/mahasiswa/<nim>` untuk pencarian NIM tepat.
3. **Update:** Klik Edit, ubah nama atau jenis lalu Simpan perubahan. API menggunakan PUT `/api/mahasiswa/<nim>`. NIM tetap, dan nilai sebelumnya tidak hilang. Perubahan jenis bisa mengubah status kelulusan.
4. **Delete:** Klik Hapus lalu konfirmasi. DELETE `/api/mahasiswa/<nim>` menghapus mahasiswa dan nilai terkait.

CRUD di sini untuk data mahasiswa; nilai hanya bisa ditambah, bukan diedit atau dihapus satu per satu. Menghapus mahasiswa menghapus seluruh nilai mahasiswa tersebut.

## Struktur database
Database otomatis dibuat pada `data/mahasiswa.db` saat berjalan lokal, atau `/data/mahasiswa.db` dalam Docker. Ada dua tabel: `mahasiswa` (NIM sebagai primary key, nama, jenis) dan `nilai` (id, NIM, nilai). NIM pada tabel nilai adalah foreign key ke mahasiswa. Relasinya satu mahasiswa dapat memiliki banyak nilai. `ON DELETE CASCADE` menghapus nilai terkait secara otomatis. Di `database.py`, parameter `?` digunakan pada query untuk memisahkan input dan SQL.

## OOP dan perhitungan
`Mahasiswa` memiliki data private, property tervalidasi, dan list nilai. `MahasiswaReguler` serta `MahasiswaBeasiswa` mewarisinya dan memiliki implementasi `status()` berbeda (polymorphism). Rata-rata dijumlahkan dan dibagi banyaknya nilai. Grade A ≥ 80, B ≥ 70, C ≥ 60, D ≥ 50, E di bawah 50. Reguler lulus ≥ 60; beasiswa ≥ 75. Tanpa nilai statusnya belum ada nilai. Dictionary di `DaftarMahasiswa` dipakai ketika objek dimuat dari database.

## Alur API dan error
Browser mengirim HTTP request JSON ke Flask (`app.py`). Endpoint memvalidasi input dan memanggil penyimpanan di `database.py`, kemudian objek model menghitung hasil dan server mengembalikan JSON. Demonstrasikan nilai 101, NIM duplikat, atau nama kosong untuk respons 400; cari NIM yang tidak ada untuk 404. Error tak terduga mendapatkan 500 tanpa menampilkan detail internal ke pengguna.

## Docker dan pengujian
Jelaskan Dockerfile: memakai Python slim, memasang Flask, menyalin program, menyiapkan folder `/data`, dan menjalankan aplikasi sebagai pengguna non-root. Jalankan `docker build -t sistem-nilai-mahasiswa .`, lalu `docker run --rm -p 5000:5000 --name sistem-nilai -v nilai-data:/data sistem-nilai-mahasiswa`. Tambahkan data, hentikan dengan Ctrl+C, jalankan lagi dan tunjukkan datanya tetap ada karena volume. Jalankan `python -m unittest discover -s tests -v` setelah dependensi terpasang untuk menunjukkan pengujian.

## Rencana waktu video
Pembukaan sekitar 1 menit; penjelasan kode, OOP, dan GitHub 4–5 menit; API, database, dan demonstrasi error 3–4 menit; Docker dan CRUD 3–4 menit. Rekam minimal 720p dengan suara jelas. Isi identitas dan tautan di README, dan atur video Google Drive agar siapa saja yang memiliki link dapat melihatnya.
