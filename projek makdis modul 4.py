
import matplotlib.pyplot as plt

# Data graf dan jarak antar-lokasi
graf = {
    "A": {"B": 5, "C": 4},
    "B": {"A": 5, "C": 3, "D": 7, "E": 6},
    "C": {"A": 4, "B": 3, "E": 5},
    "D": {"B": 7, "E": 2, "F": 4},
    "E": {"B": 6, "C": 5, "D": 2, "F": 3},
    "F": {"D": 4, "E": 3}
}

# Nama setiap lokasi
nama_lokasi = {
    "A": "sala tiga",
    "B": "jempong",
    "C": "pasar pagesangan",
    "D": "gomong",
    "E": "cakra",
    "F": "monjok"
}

# Posisi lokasi pada gambar graf
posisi = {
    "A": (0, 2),
    "B": (2, 3),
    "C": (2, 1),
    "D": (4, 3),
    "E": (4, 1),
    "F": (6, 2)
}

# Algoritma mencari rute terpendek
def dijkstra(graf, awal, tujuan):

    jarak = {lokasi: float("inf") for lokasi in graf}
    sebelumnya = {lokasi: None for lokasi in graf}
    belum_dikunjungi = set(graf)

    jarak[awal] = 0

    while belum_dikunjungi:

        sekarang = min(
            belum_dikunjungi,
            key=lambda lokasi: jarak[lokasi]
        )

        if jarak[sekarang] == float("inf"):
            break

        belum_dikunjungi.remove(sekarang)

        if sekarang == tujuan:
            break

        for tetangga, bobot in graf[sekarang].items():

            jarak_baru = jarak[sekarang] + bobot

            if jarak_baru < jarak[tetangga]:
                jarak[tetangga] = jarak_baru
                sebelumnya[tetangga] = sekarang

    # Menyusun jalur dari tujuan ke awal
    jalur = []
    lokasi = tujuan

    if jarak[tujuan] == float("inf"):
        return None, float("inf")

    while lokasi is not None:
        jalur.append(lokasi)
        lokasi = sebelumnya[lokasi]

    jalur.reverse()

    return jalur, jarak[tujuan]

# Fungsi untuk menampilkan gambar graf
def tampilkan_graf(graf, jalur):

    plt.figure(figsize=(10, 6))

    # Menggambar hubungan antar-lokasi
    for awal in graf:
        for tujuan, bobot in graf[awal].items():

            if awal < tujuan:

                x1, y1 = posisi[awal]
                x2, y2 = posisi[tujuan]

                plt.plot(
                    [x1, x2], [y1, y2],
                    color="gray",
                    linewidth=2
                )

                tengah_x = (x1 + x2) / 2
                tengah_y = (y1 + y2) / 2

                plt.text(
                    tengah_x, tengah_y + 0.12,
                    f"{bobot} km",
                    ha="center",
                    bbox=dict(facecolor="white",
                              edgecolor="none")
                )

    # Menandai rute terpendek dengan warna merah
    if jalur:
        for i in range(len(jalur) - 1):

            awal = jalur[i]
            tujuan = jalur[i + 1]

            x1, y1 = posisi[awal]
            x2, y2 = posisi[tujuan]

            plt.plot(
                [x1, x2], [y1, y2],
                color="red",
                linewidth=4
            )

    # Menggambar simpul dan nama lokasi
    for lokasi, (x, y) in posisi.items():

        plt.scatter(
            x, y,
            s=1500,
            color="skyblue",
            edgecolors="black"
        )

        plt.text(
            x, y,
            f"{lokasi}\n{nama_lokasi[lokasi]}",
            ha="center",
            va="center",
            fontsize=9,
            fontweight="bold"
        )

    plt.title("Graf Rute Pengiriman Barang")
    plt.text(
        0.02, 0.02,
        "Garis merah = rute terpendek",
        transform=plt.gca().transAxes,
        color="red"
    )

    plt.axis("off")
    plt.tight_layout()
    plt.show()

# Program utama
print("=" * 45)
print(" SISTEM PENENTUAN RUTE PENGIRIMAN BARANG ")
print("=" * 45)

print("\nDaftar lokasi:")

for kode, nama in nama_lokasi.items():
    print(kode, "-", nama)

awal = input("\nMasukkan lokasi awal: ").upper()
tujuan = input("Masukkan lokasi tujuan: ").upper()

if awal not in graf or tujuan not in graf:

    print("Kode lokasi tidak tersedia.")

else:

    jalur, total_jarak = dijkstra(graf, awal, tujuan)

    if jalur is None:

        print("Rute tidak ditemukan.")

    else:

        print("\nRute pengiriman terpendek:")

        print(
            " -> ".join(
                nama_lokasi[kode] for kode in jalur
            )
        )

        print("Kode rute:", " -> ".join(jalur))
        print("Total jarak:", total_jarak, "km")

        tampilkan_graf(graf, jalur)