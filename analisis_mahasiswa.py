import csv
import statistics

# Class untuk data mahasiswa
class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def tampilkan_data(self):
        print(self.nama, ":", self.nilai)


# Class untuk mengelola file CSV
class CSVManager:
    def __init__(self, filename):
        self.filename = filename

    def buat_csv(self, data):
        with open(self.filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Nama", "Nilai"])

            for mhs in data:
                writer.writerow([mhs.nama, mhs.nilai])

    def baca_csv(self):
        nilai = []

        with open(self.filename, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                nilai.append(float(row["Nilai"]))

        return nilai


# Class untuk analisis statistik
class AnalisisStatistik:
    def __init__(self, nilai):
        self.nilai = nilai

    def tampilkan_statistik(self):
        print("\nANALISIS STATISTIK")
        print("Jumlah Data :", len(self.nilai))
        print("Mean        :", statistics.mean(self.nilai))
        print("Median      :", statistics.median(self.nilai))
        print("Minimum     :", min(self.nilai))
        print("Maximum     :", max(self.nilai))
        print("Variance    :", statistics.variance(self.nilai))
        print("Std Dev     :", statistics.stdev(self.nilai))


# Class untuk visualisasi sederhana
class Visualisasi:
    def __init__(self, nilai):
        self.nilai = nilai

    def tampilkan_grafik(self):
        print("\nGRAFIK NILAI MAHASISWA")

        for i, n in enumerate(self.nilai):
            print("MHS", i + 1, "|" + "#" * int(n / 5), n)


# Membuat objek mahasiswa
data = [
    Mahasiswa("Mahasiswa A", 85),
    Mahasiswa("Mahasiswa B", 75),
    Mahasiswa("Mahasiswa C", 90),
    Mahasiswa("Mahasiswa D", 65),
    Mahasiswa("Mahasiswa E", 80)
]

# Membuat objek CSV
csv_manager = CSVManager("nilai.csv")

# Menyimpan data ke CSV
csv_manager.buat_csv(data)

# Membaca data CSV
nilai = csv_manager.baca_csv()

# Membuat objek analisis statistik
analisis = AnalisisStatistik(nilai)
analisis.tampilkan_statistik()

# Membuat objek visualisasi
grafik = Visualisasi(nilai)
grafik.tampilkan_grafik()
