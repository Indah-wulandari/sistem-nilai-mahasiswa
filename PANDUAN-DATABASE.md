# Memperbarui proyek ke versi SQLite

1. Cadangkan folder proyek lama. Ekstrak ZIP versi database di lokasi baru, kemudian buka folder hasil ekstraksi di VS Code. Jika ingin mengganti folder lama, salin file baru ke folder proyek lama, termasuk `database.py`, `app.py`, `Dockerfile`, `.gitignore`, `.dockerignore`, `README.md`, `templates/` dan `tests/`. Jangan hapus `.git` jika folder lama sudah terhubung Git. Jangan salin `.venv` atau `__pycache__` dari ZIP.
2. Di terminal VS Code pada folder proyek, buat ulang image karena ada kode baru:
   ```bash
   docker build -t sistem-nilai-mahasiswa .
   ```
3. Jika container lama masih berjalan, hentikan dengan Ctrl+C pada terminalnya, atau jalankan `docker stop sistem-nilai` dari terminal lain.
4. Jalankan versi baru dengan volume agar data tersimpan:
   ```bash
   docker run --rm -p 5000:5000 --name sistem-nilai -v nilai-data:/data sistem-nilai-mahasiswa
   ```
5. Buka http://localhost:5000, tambahkan mahasiswa dan nilainya, hentikan dengan Ctrl+C, lalu ulangi perintah `docker run` yang sama. Data akan tetap ada. Jangan hapus volume `nilai-data` jika ingin mempertahankan data.

Database dibuat otomatis; tidak perlu menginstal SQLite server. Saat dijalankan tanpa Docker, database berada pada `data/mahasiswa.db`. Data lama dari versi penyimpanan memori tidak dapat dipulihkan setelah aplikasi lama dihentikan. Lihat README untuk penjelasan API, uji, dan GitHub. Jangan menambahkan file database ke GitHub karena bisa memuat data pribadi.
