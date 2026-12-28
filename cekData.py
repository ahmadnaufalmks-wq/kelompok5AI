import os
from PIL import Image
import matplotlib.pyplot as plt

# Arahkan ke folder dataset_raw Anda yang berisi 8 folder kelas
dataset_dir = "dataset_raw"

ekstensi_valid = (".jpg", ".jpeg", ".png", ".bmp", ".webp")
jumlah_per_kelas = {}
file_rusak = []

for kelas in sorted(os.listdir(dataset_dir)):
    folder_kelas = os.path.join(dataset_dir, kelas)
    if not os.path.isdir(folder_kelas):
        continue

    jumlah_valid = 0
    for nama_file in os.listdir(folder_kelas):
        path_file = os.path.join(folder_kelas, nama_file)

        # 1. Cek ekstensi
        if not nama_file.lower().endswith(ekstensi_valid):
            file_rusak.append((path_file, "Bukan format gambar"))
            continue

        # 2. Cek apakah gambar bisa dibuka (tidak korup)
        try:
            with Image.open(path_file) as img:
                img.verify()
            jumlah_valid += 1
        except Exception:
            file_rusak.append((path_file, "File korup"))

    jumlah_per_kelas[kelas] = jumlah_valid

# Tampilkan hasil pengecekan
print("=== RINGKASAN JUMLAH GAMBAR PER KELAS ===")
for kelas, total in jumlah_per_kelas.items():
    print(f"- {kelas}: {total} gambar")

print(f"\nTotal file rusak/tidak valid: {len(file_rusak)}")
for path, alasan in file_rusak:
    print(f"  [!] {path} ({alasan})")
    # Hapus tanda '#' di baris bawah jika ingin langsung menghapus file rusak secara otomatis:
    # os.remove(path)

# Buat grafik batang keseimbangan kelas untuk laporan Progres Minggu 1
plt.figure(figsize=(10, 5))
bars = plt.bar(jumlah_per_kelas.keys(), jumlah_per_kelas.values(), color="#2E86AB")
plt.title("Distribusi Jumlah Gambar per Kelas (Dataset Buah & Sayur)")
plt.xlabel("Kelas")
plt.ylabel("Jumlah Gambar")
plt.xticks(rotation=30, ha="right")

for bar in bars:
    tinggi = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        tinggi + 5,
        str(tinggi),
        ha="center",
        va="bottom",
        fontsize=9,
    )

plt.tight_layout()
plt.savefig("distribusi_dataset.png", dpi=150)
plt.show()
