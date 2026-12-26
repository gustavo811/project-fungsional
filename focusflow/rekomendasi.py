"""
Modul rekomendasi.py — Menentukan urutan rekomendasi tugas yang belum selesai.
"""

from typing import Optional

from .data import DaftarTugas, STATUS_BELUM_SELESAI, Tugas
from .filter import filter_by_status, saring_tugas
from .pengurutan import urutkan_prioritas


def rekomendasi_teratas(daftar_tugas: DaftarTugas) -> DaftarTugas:
    """
    Mengembalikan seluruh tugas yang belum selesai terurut dari skor prioritas tertinggi.

    Pipeline fungsional:
        Filter (Belum Selesai) -> Urutkan Prioritas (Tertinggi)
    """
    belum_selesai = saring_tugas(daftar_tugas, filter_by_status(STATUS_BELUM_SELESAI))
    return urutkan_prioritas(belum_selesai)


def rekomendasi_tugas(daftar_tugas: DaftarTugas) -> Optional[Tugas]:
    """
    Mengembalikan satu tugas dengan prioritas tertinggi yang belum selesai.
    Jika seluruh tugas sudah selesai atau daftar kosong, mengembalikan None.
    """
    terurut = rekomendasi_teratas(daftar_tugas)
    return terurut[0] if terurut else None
