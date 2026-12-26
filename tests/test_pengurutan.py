"""Unit testing untuk modul pengurutan.py dan rekomendasi.py."""

import unittest

from focusflow import (
    IDX_ID,
    perbarui_status,
    rekomendasi_teratas,
    rekomendasi_tugas,
    tugas_mahasiswa,
    urutkan_prioritas,
)


class TestPengurutanDanRekomendasi(unittest.TestCase):
    def test_urutkan_prioritas_tertinggi_di_awal(self):
        # Skenario 7: urutan skor tertinggi -> T001 (8), T003 (7), T002 (6), T005 (5), T004 (4)
        terurut = urutkan_prioritas(tugas_mahasiswa)
        self.assertEqual(
            tuple(map(lambda t: t[IDX_ID], terurut)),
            ("T001", "T003", "T002", "T005", "T004"),
        )

    def test_immutability_pengurutan(self):
        # Skenario 13: data awal tidak berubah setelah pengurutan
        salinan_awal = tuple(tugas_mahasiswa)
        _ = urutkan_prioritas(tugas_mahasiswa)
        self.assertEqual(tugas_mahasiswa, salinan_awal)
        self.assertEqual(
            tuple(map(lambda t: t[IDX_ID], tugas_mahasiswa)),
            ("T001", "T002", "T003", "T004", "T005"),
        )

    def test_rekomendasi_tugas_dari_data_sampel(self):
        # Skenario 10: rekomendasi tugas belum selesai dengan skor tertinggi adalah T001
        rekomendasi = rekomendasi_tugas(tugas_mahasiswa)
        self.assertIsNotNone(rekomendasi)
        self.assertEqual(rekomendasi[IDX_ID], "T001")

        # Tugas T004 (Selesai) tidak masuk dalam daftar rekomendasi
        semua_rekomendasi = rekomendasi_teratas(tugas_mahasiswa)
        self.assertEqual(
            tuple(map(lambda t: t[IDX_ID], semua_rekomendasi)),
            ("T001", "T003", "T002", "T005"),
        )

    def test_rekomendasi_jika_semua_tugas_selesai(self):
        # Skenario 11: tidak ada rekomendasi jika semua tugas selesai
        semua_selesai = tugas_mahasiswa
        for tugas in tugas_mahasiswa:
            semua_selesai = perbarui_status(semua_selesai, tugas[IDX_ID], "Selesai")

        self.assertIsNone(rekomendasi_tugas(semua_selesai))
        self.assertEqual(rekomendasi_teratas(semua_selesai), ())


if __name__ == "__main__":
    unittest.main()
