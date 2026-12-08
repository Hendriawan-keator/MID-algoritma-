# NIM  : 22615015
# Nama : hendriawan Saputra
# Soal 3 - Rekap Nilai Praktikum

# Masukan: list data berisi 3 tuple (nama, tugas, kuis)
data = []
for i in range(1, 4):
    print(f"Data ke-{i}")
    nama = input("  Nama  : ")
    tugas = float(input("  Tugas : "))
    kuis = float(input("  Kuis  : "))
    data.append((nama, tugas, kuis))

total = 0

print()
print(f"{'Nama':<10}{'Tugas':>10}{'Kuis':>10}{'Akhir':>10}")
print("-" * 40)

# Satu loop untuk memproses semua tuple
for nama, tugas, kuis in data:
    akhir = 0.60 * tugas + 0.40 * kuis
    total = total + akhir
    print(f"{nama:<10}{tugas:>10.2f}{kuis:>10.2f}{akhir:>10.2f}")

rata = total / len(data)
print("-" * 40)
print(f"{'Rata-rata nilai akhir kelas':<30}{rata:>10.2f}")