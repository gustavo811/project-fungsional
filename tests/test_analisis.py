"""Unit testing untuk modul analisis.py (statistik, rekursi, lazy evaluation)."""

import inspect
import unittest

from focusflow import (
    IDX_ID,
    ambil_tugas_urgent,
    hitung_statistik,
    hitung_tugas,
    hitung_tugas_belum_selesai,
    hitung_tugas_selesai,
    kelompokkan_kesulitan,
    tugas_mahasiswa,
    tugas_urgent,
)


class TestAnalisis(unittest.TestCase):
    def test_tugas_urgent_deadline_maksimal_3_hari(self):
        # Skenario 8: tugas belum selesai dengan deadline <= 3 hari -> T001, T002, T003
        hasil = tuple(tugas_urgent(tugas_mahasiswa, batas_hari=3))
        self.assertEqual(
            tuple(map(lambda t: t[IDX_ID], hasil)),
            ("T001", "T002", "T003"),
        )

    def test_lazy_evaluation_generator_diproses_sebagian(self):
        # Skenario 15: generator diproses sesuai kebutuhan menggunakan islice
        gen = tugas_urgent(tugas_mahasiswa, batas_hari=3)
        self.assertTrue(inspect.isgenerator(gen))

        pertama = next(gen)
        self.assertEqual(pertama[IDX_ID], "T001")

        dua_teratas = ambil_tugas_urgent(tugas_mahasiswa, jumlah=2, batas_hari=3)
        self.assertEqual(tuple(map(lambda t: t[IDX_ID], dua_teratas)), ("T001", "T002"))

    def test_fungsi_rekursif(self):
        self.assertEqual(hitung_tugas(tugas_mahasiswa), 5)
        self.assertEqual(hitung_tugas_belum_selesai(tugas_mahasiswa), 4)
        self.assertEqual(hitung_tugas_selesai(tugas_mahasiswa), 1)
        self.assertEqual(hitung_tugas(()), 0)

    def test_hitung_statistik(self):
        # Skenario 9: jumlah selesai dan belum selesai sesuai data masukan
        statistik = dict(hitung_statistik(tugas_mahasiswa))
        self.assertEqual(statistik["total"], 5)
        self.assertEqual(statistik["selesai"], 1)
        self.assertEqual(statistik["belum_selesai"], 4)
        self.assertEqual(statistik["mendekati_deadline"], 3)
        self.assertEqual(statistik["kesulitan_tinggi"], 2)
        self.assertEqual(statistik["kesulitan_sedang"], 2)
        self.assertEqual(statistik["kesulitan_rendah"], 1)

    def test_kelompokkan_kesulitan(self):
        kelompok = dict(kelompokkan_kesulitan(tugas_mahasiswa))
        self.assertEqual(tuple(map(lambda t: t[IDX_ID], kelompok["Tinggi"])), ("T001", "T003"))
        self.assertEqual(tuple(map(lambda t: t[IDX_ID], kelompok["Sedang"])), ("T002", "T005"))
        self.assertEqual(tuple(map(lambda t: t[IDX_ID], kelompok["Rendah"])), ("T004",))


if __name__ == "__main__":
    unittest.main()
