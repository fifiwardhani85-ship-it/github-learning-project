# Dasar Git dan GitHub

Dokumen ini merangkum konsep inti version control yang dipraktikkan pada repository `github-learning-project`.

## Perbedaan Git dan GitHub

| Aspek | Git | GitHub |
| :--- | :--- | :--- |
| Jenis | Distributed Version Control System (aplikasi CLI) | Layanan hosting repository Git berbasis cloud |
| Lokasi | Berjalan lokal di komputer (Ubuntu Terminal) | Berjalan online melalui web dan API |
| Fungsi utama | Mencatat riwayat perubahan file, branching, dan merge | Menyimpan remote repository, kolaborasi, Pull Request, dan code review |
| Kebutuhan internet | Tidak wajib untuk commit dan branch lokal | Wajib untuk push, pull, clone dari remote, dan PR |

## Istilah Inti

### Repository
Folder project yang riwayat perubahannya dikelola oleh Git. Di dalam folder repository terdapat direktori tersembunyi `.git/` yang menyimpan seluruh data riwayat.
- **Local repository**: salinan repository di komputer lokal (`/home/.../github-learning-project`).
- **Remote repository**: salinan repository di server GitHub (`github.com/<username>/github-learning-project`).

### Working Directory, Staging Area, dan Commit
Git memproses perubahan melalui tiga tahap:
1. **Working Directory**: file yang sedang diubah di folder project.
2. **Staging Area (Index)**: perubahan yang sudah dipilih menggunakan `git add` dan siap dicatat.
3. **Commit**: rekaman perubahan (*snapshot*) permanen di riwayat repository, dibuat menggunakan `git commit` beserta pesan penjelas (*commit message*).

### Branch
Jalur pengembangan terpisah dari branch utama (`main`). Branch memungkinkan pengerjaan fitur atau perbaikan dokumentasi tanpa mengganggu kode stabil yang sudah ada di `main`.

Contoh pada project ini: branch `feature/update-documentation` dibuat untuk memperbarui dokumentasi sebelum digabungkan kembali ke `main`.

### Merge
Proses menggabungkan riwayat commit dari satu branch (misalnya `feature/update-documentation`) ke branch tujuan (misalnya `main`).

### Remote, Push, Pull, dan Clone
- **Remote (`origin`)**: alamat repository di GitHub yang terhubung ke repository lokal.
- **Push**: mengirim commit lokal ke remote repository.
- **Pull**: mengambil perubahan terbaru dari remote repository sekaligus menggabungkannya ke branch lokal.
- **Clone**: membuat salinan penuh repository dari GitHub ke komputer lokal.

## Prinsip Keamanan Dasar

- Jangan pernah melakukan commit file berisi password, token API, atau private key (misalnya `.env`, `*.pem`, `*.key`, `id_rsa`).
- Gunakan `.gitignore` sejak awal project agar file sensitif dan file sementara tidak ikut terlacak Git.
- Untuk identitas commit publik, pertimbangkan memakai alamat noreply GitHub agar email pribadi tidak terekspos.
