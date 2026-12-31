# Alur Kerja Git dan GitHub

Dokumen ini menjelaskan workflow standar yang diterapkan pada `github-learning-project`, mulai dari perubahan file lokal hingga penggabungan melalui Pull Request.

## 1. Alur Dasar Perubahan File (Local)

```text
Ubah / Tambah File -> git status -> git diff -> git add -> git commit -> git log
```

1. Lakukan perubahan pada file (contoh: menambah baris data di `data/data_barang.txt`).
2. Jalankan `git status` untuk memastikan file mana saja yang berubah.
3. Jalankan `git diff` untuk meninjau baris yang ditambah, diubah, atau dihapus sebelum disimpan.
4. Jalankan `git add <file>` untuk memindahkan perubahan ke staging area.
5. Jalankan `git commit -m "Pesan commit yang jelas"` untuk mencatat snapshot perubahan.
6. Jalankan `git log --oneline` untuk memverifikasi commit tercatat di riwayat.

## 2. Alur Sinkronisasi dengan GitHub (Remote)

```text
Local (main) --git push--> GitHub (origin/main)
Local (main) <--git pull-- GitHub (origin/main)
Komputer lain <--git clone-- GitHub (origin/main)
```

- Gunakan `git remote add origin <url-repo>` satu kali untuk menghubungkan repository lokal ke GitHub.
- Gunakan `git push -u origin main` pada pengiriman pertama agar branch lokal melacak branch remote `origin/main`.
- Sebelum mulai bekerja di hari berikutnya atau dari perangkat lain, jalankan `git pull origin main` agar kode lokal tetap sinkron.
- Untuk mengambil salinan repository ke folder atau komputer baru (misalnya Ubuntu VirtualBox), gunakan `git clone <url-repo>`.

## 3. Alur Branching, Merge, dan Pull Request

Untuk menjaga branch `main` tetap stabil, perubahan baru sebaiknya dikerjakan di branch terpisah:

```text
main
 └── feature/update-documentation
       ├── ubah dokumentasi
       ├── git add & git commit
       ├── git push -u origin feature/update-documentation
       └── Pull Request ke main -> Review -> Merge
```

Langkah ringkas:
1. Pastikan posisi berada di `main` dan sudah terbaru (`git switch main && git pull origin main`).
2. Buat dan pindah ke branch baru:
   ```bash
   git switch -c feature/update-documentation
   ```
3. Lakukan perubahan file, lalu `git add` dan `git commit`.
4. Kirim branch ke GitHub:
   ```bash
   git push -u origin feature/update-documentation
   ```
5. Buka Pull Request (PR) di GitHub dari `feature/update-documentation` ke `main`.
6. Lakukan pengecekan perubahan (*code review*): pastikan tidak ada typo, file tidak relevan, atau informasi sensitif.
7. Setelah disetujui, gabungkan (*merge*) PR ke `main`.
8. Kembali ke `main` di lokal dan sinkronkan hasil merge:
   ```bash
   git switch main
   git pull origin main
   ```

## 4. Pedoman Pesan Commit

Tulis pesan commit yang singkat, jelas, dan menjelaskan *apa* yang berubah:
- Baik: `Initial project structure`, `Add basic Python example`, `Update sample inventory data`
- Kurang jelas: `update`, `fix`, `coba`, `revisi 1`

## 5. Checklist Code Review (Pull Request)

Sebelum melakukan merge Pull Request ke `main`, periksa hal berikut:
- Judul dan deskripsi PR menjelaskan perubahan yang dilakukan.
- Tidak ada file sementara, cache (`__pycache__/`), atau credential sensitif yang ikut masuk.
- Perubahan dokumentasi konsisten dengan struktur folder dan isi project sebenarnya.
- Jika ada perubahan kode (`src/hello.py`), pastikan program masih berjalan tanpa error.

## 6. Penanganan Masalah Umum

| Kondisi | Penyebab Umum | Langkah Penanganan |
| :--- | :--- | :--- |
| `Author identity unknown` saat commit | `user.name` atau `user.email` belum diatur | Atur identitas dengan `git config --global user.name` dan `user.email` |
| `rejected (non-fast-forward)` saat push | Remote memiliki commit baru yang belum ada di lokal | Jalankan `git pull origin main`, selesaikan konflik jika ada, lalu push ulang |
| Merge conflict | Dua branch mengubah baris yang sama pada file yang sama | Buka file yang ditandai `<<<<<<<`, pilih isi akhir yang benar, hapus marker konflik, lalu `git add` dan `git commit` |
| File sensitif tidak sengaja ter-stage | File belum masuk `.gitignore` | Jalankan `git restore --staged <file>` dan tambahkan polanya ke `.gitignore` |
