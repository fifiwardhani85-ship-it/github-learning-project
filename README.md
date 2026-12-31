# github-learning-project

Repository latihan individu PKL untuk mempelajari dan mempraktikkan dasar Git serta GitHub dalam alur kerja pengembangan perangkat lunak.
Repository latihan individu PKL untuk mempelajari dan mempraktikkan dasar Git serta GitHub dalam alur kerja pengembangan perangkat lunak.

## Tujuan Project
1. Memahami Git sebagai sistem version control untuk mengelola perubahan kode.1. Memahami Git sebagai sistem version control untuk mengelola perubahan kode.
1. Memahami konsep dasar version control (Git dan GitHub).
2. Mempraktikkan perintah inti Git: `init`, `config`, `status`, `diff`, `add`, `commit`, dan `log`.
3. Mempraktikkan sinkronisasi repository lokal dengan remote GitHub (`remote`, `push`, `pull`, `clone`).
4. Mempraktikkan workflow kolaborasi menggunakan `branch`, `switch`, `merge`, dan Pull Request.
5. Menerapkan praktik dasar yang rapi melalui `README.md`, `.gitignore`, pesan commit yang jelas, serta menjaga agar file sensitif tidak ikut terunggah.

## Tools yang Digunakan

| Komponen | Keterangan |
| :--- | :--- |
| Sistem Operasi | Ubuntu Linux (VirtualBox) pada host Windows 11 |
| Version Control | Git (CLI) |
| Remote Hosting | GitHub |
| Contoh Bahasa Pemrograman | Python 3 (tanpa library eksternal) |

## Struktur Repository

```text
github-learning-project/
├── README.md
├── .gitignore
├── src/
│   └── hello.py
├── data/
│   └── data_barang.txt
├── docs/
│   ├── git-basics.md
│   ├── git-workflow.md
│   └── command-reference.md
└── screenshots/
    └── README.md
```

| Path | Deskripsi |
| :--- | :--- |
| `.gitignore` | Daftar pola file Python, environment lokal, IDE, OS, dan credential yang diabaikan Git |
| `src/hello.py` | Script Python sederhana untuk membaca dan menampilkan ringkasan `data/data_barang.txt` |
| `data/data_barang.txt` | Data barang contoh untuk latihan pelacakan perubahan (`git diff` dan `git commit`) |
| `docs/git-basics.md` | Konsep dasar Git, GitHub, repository, staging area, commit, branch, merge, dan remote |
| `docs/git-workflow.md` | Alur kerja lokal, sinkronisasi remote, branching, Pull Request, dan pedoman pesan commit |
| `docs/command-reference.md` | Tabel referensi perintah Git beserta fungsi dan contoh penggunaannya |
| `screenshots/README.md` | Daftar bukti tangkapan layar praktik yang perlu dilengkapi |

## Ringkasan Praktik Git dan GitHub

| Tahap | Kegiatan | Status Lokal |
| :--- | :--- | :--- |
| Repository setup | `git init -b main`, identitas Git, `.gitignore`, initial commit | Selesai |
| Version control | Edit `data/data_barang.txt`, `git status`, `git diff`, `git add`, `git commit`, `git log` | Selesai |
| Dokumentasi | Penyusunan `docs/git-basics.md`, `docs/git-workflow.md`, `docs/command-reference.md`, dan `screenshots/README.md` | Selesai |
| Branching & merge | Branch `feature/update-documentation`, commit perubahan dokumentasi, Pull Request #1 di-merge ke `main` | Selesai |
| Remote repository | Menghubungkan remote `origin`, `git push`, `git pull`, dan uji `git clone` | Selesai |

## Cara Menjalankan Contoh Program

Pastikan Python 3 sudah terpasang, lalu jalankan perintah berikut dari folder utama repository:

```bash
python3 src/hello.py
```

Contoh output:

```text
Halo! Ini adalah contoh program latihan Git dan GitHub (PKL).
Repository: github-learning-project

Ringkasan data barang (5 item):
- [BRG-001] Keyboard Mechanical (Aksesoris) - Stok: 18
- [BRG-002] Mouse Wireless (Aksesoris) - Stok: 24
- [BRG-003] Monitor 24 Inch (Display) - Stok: 8
- [BRG-004] Kabel HDMI 2m (Kabel) - Stok: 30
- [BRG-005] USB Hub 4 Port (Aksesoris) - Stok: 12
```

## Dokumentasi Lengkap

- [Dasar Git dan GitHub](docs/git-basics.md)
- [Alur Kerja Git dan GitHub](docs/git-workflow.md)
- [Referensi Perintah Git](docs/command-reference.md)
- [Checklist Bukti Screenshot](screenshots/README.md)
Praktik verifikasi repository dilakukan melalui Debian Linux menggunakan koneksi SSH PuTTY.

