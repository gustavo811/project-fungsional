"""Unit testing untuk modul validasi.py dan immutability pembaruan data."""

import unittest

from focusflow import (
    IDX_STATUS,
    perbarui_status,
    tambah_tugas,
    tugas_mahasiswa,
    validasi_data_tugas,
    validasi_tugas,
)


class TestValidasi(unittest.TestCase):
    def test_validasi_tugas_valid(self):
        tugas = ("T010", "Makalah AI", "Kecerdasan Buatan", 4, "Sedang", "Belum Selesai")
        valid, error = validasi_tugas(tugas)
        self.assertTrue(valid)
        self.assertEqual(error, ())

    def test_validasi_deadline_negatif(self):
        # Skenario 12: deadline bernilai negatif ditolak
        valid, error = validasi_data_tugas(
            "T011", "Tugas Minus", "Basis Data", -2, "Tinggi", "Belum Selesai"
        )
        self.assertFalse(valid)
        self.assertTrue(any("negatif" in pesan.lower() for pesan in error))

    def test_validasi_kesulitan_tidak_valid(self):
        valid, error = validasi_data_tugas(
            "T012", "Tugas Salah", "Jaringan Komputer", 2, "Ekstrem", "Belum Selesai"
        )
        self.assertFalse(valid)
        self.assertTrue(any("kesulitan" in pesan.lower() for pesan in error))

    def test_validasi_status_tidak_valid(self):
        valid, error = validasi_data_tugas(
            "T013", "Tugas Salah", "Jaringan Komputer", 2, "Tinggi", "Ditunda"
        )
        self.assertFalse(valid)
        self.assertTrue(any("status" in pesan.lower() for pesan in error))

    def test_validasi_nama_dan_matkul_kosong(self):
        valid, error = validasi_data_tugas(
            "T014", "   ", "", 2, "Rendah", "Belum Selesai"
        )
        self.assertFalse(valid)
        self.assertGreaterEqual(len(error), 2)

    def test_validasi_bukan_tuple_enam_elemen(self):
        valid, error = validasi_tugas(("T015", "Pendek"))
        self.assertFalse(valid)
        self.assertEqual(len(error), 1)

    def test_immutability_tambah_dan_perbarui_status(self):
        # Skenario 13: operasi tidak mengubah data awal
        salinan_awal = tuple(tugas_mahasiswa)
        tugas_baru = ("T006", "Quiz FP", "Pemrograman Fungsional", 1, "Sedang", "Belum Selesai")
        hasil_tambah = tambah_tugas(tugas_mahasiswa, tugas_baru)
        hasil_update = perbarui_status(tugas_mahasiswa, "T001", "Selesai")

        self.assertEqual(tugas_mahasiswa, salinan_awal)
        self.assertEqual(len(tugas_mahasiswa), 5)
        self.assertEqual(len(hasil_tambah), 6)
        self.assertEqual(tugas_mahasiswa[0][IDX_STATUS], "Belum Selesai")
        self.assertEqual(hasil_update[0][IDX_STATUS], "Selesai")


if __name__ == "__main__":
    unittest.main()
