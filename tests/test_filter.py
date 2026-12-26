"""Unit testing untuk modul filter.py (currying & partial application)."""

import unittest

from focusflow import (
    IDX_ID,
    IDX_KESULITAN,
    IDX_MATA_KULIAH,
    IDX_STATUS,
    buat_filter_kategori,
    filter_by_kategori,
    filter_by_kesulitan,
    filter_by_status,
    saring_tugas,
    tugas_mahasiswa,
)


class TestFilter(unittest.TestCase):
    def test_filter_status_belum_selesai(self):
        # Skenario 4: hanya tugas belum selesai yang muncul
        hasil = saring_tugas(tugas_mahasiswa, filter_by_status("Belum Selesai"))
        self.assertEqual(len(hasil), 4)
        self.assertTrue(all(t[IDX_STATUS] == "Belum Selesai" for t in hasil))

    def test_filter_status_selesai(self):
        # Skenario 5: hanya tugas selesai yang muncul
        hasil = saring_tugas(tugas_mahasiswa, filter_by_status("Selesai"))
        self.assertEqual(len(hasil), 1)
        self.assertEqual(hasil[0][IDX_ID], "T004")

    def test_filter_kategori_jaringan_komputer(self):
        # Skenario 6: memilih kategori Jaringan Komputer
        hasil = saring_tugas(tugas_mahasiswa, filter_by_kategori("Jaringan Komputer"))
        self.assertEqual(len(hasil), 1)
        self.assertEqual(hasil[0][IDX_MATA_KULIAH], "Jaringan Komputer")

    def test_filter_kategori_case_insensitive_dan_curried(self):
        filter_basis_data = buat_filter_kategori("basis data")
        hasil = filter_basis_data(tugas_mahasiswa)
        self.assertEqual(len(hasil), 1)
        self.assertEqual(hasil[0][IDX_ID], "T005")

    def test_filter_kesulitan(self):
        hasil = saring_tugas(tugas_mahasiswa, filter_by_kesulitan("Tinggi"))
        self.assertEqual(len(hasil), 2)
        self.assertTrue(all(t[IDX_KESULITAN] == "Tinggi" for t in hasil))


if __name__ == "__main__":
    unittest.main()
