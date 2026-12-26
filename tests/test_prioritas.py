"""Unit testing untuk modul prioritas.py."""

import unittest

from focusflow import hitung_prioritas, hitung_semua_skor, tugas_mahasiswa


class TestPrioritas(unittest.TestCase):
    def test_deadline_1_hari_kesulitan_tinggi(self):
        # Skenario 1: deadline 1 hari, kesulitan tinggi -> skor 8
        self.assertEqual(hitung_prioritas(1, "Tinggi"), 8)

    def test_deadline_3_hari_kesulitan_sedang(self):
        # Skenario 2: deadline 3 hari, kesulitan sedang -> skor 6
        self.assertEqual(hitung_prioritas(3, "Sedang"), 6)

    def test_deadline_7_hari_kesulitan_rendah(self):
        # Skenario 3: deadline 7 hari, kesulitan rendah -> skor 4
        self.assertEqual(hitung_prioritas(7, "Rendah"), 4)

    def test_deadline_lebih_dari_7_hari(self):
        self.assertEqual(hitung_prioritas(10, "Tinggi"), 4)
        self.assertEqual(hitung_prioritas(14, "Rendah"), 2)

    def test_hitung_semua_skor_sampel(self):
        # Sesuai tabel contoh Subbab 3.7: T001=8, T002=6, T003=7, T004=4, T005=5
        self.assertEqual(hitung_semua_skor(tugas_mahasiswa), (8, 6, 7, 4, 5))

    def test_pure_function_deterministik(self):
        # Skenario 14: dipanggil dua kali dengan masukan sama -> keluaran sama
        hasil_pertama = hitung_prioritas(2, "Tinggi")
        hasil_kedua = hitung_prioritas(2, "Tinggi")
        self.assertEqual(hasil_pertama, 7)
        self.assertEqual(hasil_pertama, hasil_kedua)

    def test_input_tidak_valid_raise_value_error(self):
        with self.assertRaises(ValueError):
            hitung_prioritas(-1, "Tinggi")
        with self.assertRaises(ValueError):
            hitung_prioritas(2, "Mustahil")


if __name__ == "__main__":
    unittest.main()
