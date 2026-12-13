import unittest
from filkom import Layanan, Pemeriksa, Pengajuan


class UjiKelengkapan(unittest.TestCase):
    def setUp(self):
        self.tu = Pemeriksa()
        self.pkl = Layanan("PKL", frozenset({"formulir", "proposal"}))
        self.lengkap = Pengajuan("P01", self.pkl, self.pkl.wajib)

    def test_01_lengkap(self):
        self.assertEqual(self.tu.kirim(self.lengkap), ())
        self.assertEqual(self.tu.antrean, {"P01": self.lengkap})

    def test_02_kurang_satu(self):
        data = Pengajuan("P01", self.pkl, frozenset({"formulir"}))
        self.assertEqual(self.tu.kirim(data), ("proposal",))
        self.assertFalse(self.tu.antrean)

    def test_03_kosong(self):
        data = Pengajuan("P01", self.pkl, frozenset())
        self.assertEqual(self.tu.kirim(data), ("formulir", "proposal"))
        self.assertFalse(self.tu.antrean)

    def test_04_berkas_lain(self):
        data = Pengajuan("P01", self.pkl, frozenset({"formulir", "foto"}))
        self.assertEqual(self.tu.kirim(data), ("proposal",))
        self.assertFalse(self.tu.antrean)

    def test_05_perbaikan(self):
        awal = Pengajuan("P01", self.pkl, frozenset({"formulir"}))
        self.assertEqual(self.tu.kirim(awal), ("proposal",))
        self.assertFalse(self.tu.antrean)
        self.assertEqual(self.tu.kirim(self.lengkap), ())
        self.assertEqual(self.tu.antrean, {"P01": self.lengkap})

    def test_06_kirim_ulang(self):
        self.tu.kirim(self.lengkap)
        self.assertEqual(self.tu.kirim(self.lengkap), ())
        self.assertEqual(len(self.tu.antrean), 1)

    def test_07_beda_layanan(self):
        skripsi = Layanan("Skripsi", frozenset({"persetujuan"}))
        data = Pengajuan("S01", skripsi, self.pkl.wajib)
        self.assertEqual(self.tu.kirim(data), ("persetujuan",))
        self.assertFalse(self.tu.antrean)

    def test_08_nomor_bentrok(self):
        self.tu.kirim(self.lengkap)
        lain = Pengajuan("P01", self.pkl, frozenset())
        with self.assertRaises(ValueError):
            self.tu.kirim(lain)
        self.assertEqual(self.tu.antrean["P01"], self.lengkap)

    def test_09_syarat_kosong(self):
        with self.assertRaises(ValueError):
            Layanan("PKL", frozenset())

    def test_10_nomor_kosong(self):
        with self.assertRaises(ValueError):
            Pengajuan(" ", self.pkl, self.pkl.wajib)

    def test_11_spasi_nomor(self):
        data = Pengajuan(" P01 ", self.pkl, self.pkl.wajib)
        self.assertEqual(self.tu.kirim(data), ())
        self.assertEqual(self.tu.kirim(self.lengkap), ())
        self.assertEqual(self.tu.antrean, {"P01": self.lengkap})

    def test_12_kapitalisasi_kode(self):
        pkl = Layanan("PKL", frozenset({" FORMULIR ", "Proposal"}))
        berkas = frozenset({"Formulir", " PROPOSAL "})
        self.assertEqual(pkl.kekurangan(berkas), ())
        self.tu.kirim(self.lengkap)
        self.assertEqual(self.tu.kirim(Pengajuan(" P01 ", pkl, berkas)), ())
        self.assertEqual(len(self.tu.antrean), 1)

    def test_13_kode_ganda(self):
        berkas = frozenset({"Formulir", " FORMULIR ", " "})
        data = Pengajuan("P01", self.pkl, berkas)
        self.assertEqual(self.tu.kirim(data), ("proposal",))
        self.assertFalse(self.tu.antrean)

    def test_14_bentrok_setelah_normalisasi(self):
        self.tu.kirim(self.lengkap)
        lain = Pengajuan(" P01 ", self.pkl, frozenset({"foto"}))
        with self.assertRaises(ValueError):
            self.tu.kirim(lain)
        self.assertEqual(self.tu.antrean, {"P01": self.lengkap})

