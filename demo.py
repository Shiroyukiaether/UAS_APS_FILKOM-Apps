from filkom import Layanan, Pemeriksa, Pengajuan

pkl = Layanan("PKL", frozenset({"formulir", "proposal"}))
tu = Pemeriksa()
contoh = [
    ("P01", {"Formulir"}),
    (" P01 ", {"Formulir", " PROPOSAL "}),
    ("P01", {"formulir", "proposal"}),
]
for nomor, berkas in contoh:
    data = Pengajuan(nomor, pkl, frozenset(berkas))
    kurang = tu.kirim(data)
    print(data.nomor, "|", "Kurang: " + ", ".join(kurang) if kurang else "Lengkap",
          "| Jumlah pengajuan di antrean TU:", len(tu.antrean))

