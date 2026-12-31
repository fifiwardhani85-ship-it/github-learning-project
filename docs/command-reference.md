# Referensi Perintah Git

Tabel berikut berisi perintah Git yang digunakan selama praktik pada repository `github-learning-project`.

## Setup dan Konfigurasi

| Perintah | Fungsi | Contoh Penggunaan |
| :--- | :--- | :--- |
| `git --version` | Mengecek apakah Git terpasang dan melihat versinya | `git --version` |
| `git config --global user.name` | Mengatur nama penulis commit | `git config --global user.name "nama-user"` |
| `git config --global user.email` | Mengatur email penulis commit | `git config --global user.email "email@users.noreply.github.com"` |
| `git config --list` | Menampilkan konfigurasi Git aktif | `git config --list` |

## Inisialisasi dan Pelacakan Perubahan

| Perintah | Fungsi | Contoh Penggunaan |
| :--- | :--- | :--- |
| `git init -b main` | Membuat repository lokal baru dengan branch utama `main` | `git init -b main` |
| `git status` | Melihat status file (untracked, modified, staged) | `git status` |
| `git diff` | Melihat perbedaan baris perubahan yang belum di-stage | `git diff data/data_barang.txt` |
| `git diff --staged` | Melihat perbedaan perubahan yang sudah di-stage | `git diff --staged` |
| `git add` | Memindahkan perubahan ke staging area | `git add src/hello.py` |
| `git restore --staged` | Membatalkan stage file tanpa menghapus perubahan lokal | `git restore --staged nama_file` |
| `git commit -m` | Menyimpan snapshot perubahan dari staging area | `git commit -m "Add basic Python example"` |
| `git log --oneline` | Menampilkan riwayat commit secara ringkas | `git log --oneline` |
| `git log --oneline --graph --all` | Menampilkan grafik riwayat commit dari semua branch | `git log --oneline --graph --all` |

## Branch dan Merge

| Perintah | Fungsi | Contoh Penggunaan |
| :--- | :--- | :--- |
| `git branch` | Menampilkan daftar branch lokal | `git branch` |
| `git switch -c` | Membuat branch baru sekaligus berpindah ke sana | `git switch -c feature/update-documentation` |
| `git switch` | Berpindah ke branch yang sudah ada | `git switch main` |
| `git merge` | Menggabungkan branch lain ke branch aktif | `git merge feature/update-documentation` |

## Sinkronisasi Remote (GitHub)

| Perintah | Fungsi | Contoh Penggunaan |
| :--- | :--- | :--- |
| `git remote add origin` | Menghubungkan repo lokal dengan URL remote GitHub | `git remote add origin https://github.com/<user>/github-learning-project.git` |
| `git remote -v` | Memverifikasi alamat remote yang terdaftar | `git remote -v` |
| `git push -u origin main` | Mengirim commit lokal ke GitHub dan mengatur tracking branch | `git push -u origin main` |
| `git pull origin main` | Mengambil dan menggabungkan perubahan terbaru dari GitHub | `git pull origin main` |
| `git clone` | Menyalin repository dari GitHub ke lokal | `git clone https://github.com/<user>/github-learning-project.git` |
