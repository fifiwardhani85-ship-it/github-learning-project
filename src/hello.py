from pathlib import Path


def load_items(file_path: Path) -> list[dict[str, str]]:
    """Membaca daftar barang sederhana dari file teks."""
    items: list[dict[str, str]] = []
    if not file_path.exists():
        return items

    lines = [line.strip() for line in file_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    for line in lines[1:]:
        parts = [part.strip() for part in line.split("|")]
        if len(parts) == 4:
            items.append(
                {
                    "kode": parts[0],
                    "nama": parts[1],
                    "kategori": parts[2],
                    "stok": parts[3],
                }
            )
    return items


def main() -> None:
    print("Halo! Ini adalah contoh program latihan Git dan GitHub (PKL).")
    print("Repository: github-learning-project")

    data_file = Path(__file__).resolve().parent.parent / "data" / "data_barang.txt"
    items = load_items(data_file)

    if not items:
        print("\nTidak ada data barang yang ditemukan.")
        return

    print(f"\nRingkasan data barang ({len(items)} item):")
    for item in items:
        print(f"- [{item['kode']}] {item['nama']} ({item['kategori']}) - Stok: {item['stok']}")


if __name__ == "__main__":
    main()
