import os
import random
import shutil

# Konfigurasi folder & rasio
source_dir = "dataset_raw"
output_dir = "dataset_split"
train_ratio = 0.80
val_ratio = 0.10
# Sisa otomatis masuk ke test (10%)

random.seed(42)  # Supaya hasil acak selalu konsisten
ekstensi_valid = (".jpg", ".jpeg", ".png", ".bmp", ".webp")

# Hapus folder output lama jika skrip dijalankan ulang
if os.path.exists(output_dir):
    shutil.rmtree(output_dir)

ringkasan = {"train": 0, "val": 0, "test": 0}

print(f"{'Kelas':<15} | {'Train':>6} | {'Val':>6} | {'Test':>6} | {'Total':>6}")
print("-" * 52)

for kelas in sorted(os.listdir(source_dir)):
    folder_kelas = os.path.join(source_dir, kelas)
    if not os.path.isdir(folder_kelas):
        continue

    files = [f for f in os.listdir(folder_kelas) if f.lower().endswith(ekstensi_valid)]
    random.shuffle(files)

    total = len(files)
    n_train = int(total * train_ratio)
    n_val = int(total * val_ratio)

    splits = {
        "train": files[:n_train],
        "val": files[n_train : n_train + n_val],
        "test": files[n_train + n_val :],
    }

    for split_name, split_files in splits.items():
        dest_folder = os.path.join(output_dir, split_name, kelas)
        os.makedirs(dest_folder, exist_ok=True)
        for nama_file in split_files:
            shutil.copy2(
                os.path.join(folder_kelas, nama_file),
                os.path.join(dest_folder, nama_file),
            )
        ringkasan[split_name] += len(split_files)

    print(
        f"{kelas:<15} | {len(splits['train']):>6} | "
        f"{len(splits['val']):>6} | {len(splits['test']):>6} | {total:>6}"
    )

print("-" * 52)
print(
    f"{'TOTAL':<15} | {ringkasan['train']:>6} | "
    f"{ringkasan['val']:>6} | {ringkasan['test']:>6} | "
    f"{sum(ringkasan.values()):>6}"
)
print(f"\nSelesai! Dataset tersimpan rapi di folder '{output_dir}/'.")
