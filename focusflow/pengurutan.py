"""
Modul pengurutan.py — Pengurutan tugas berdasarkan skor prioritas tertinggi.
"""

from typing import Tuple

from .data import DaftarTugas, IDX_ID, IDX_SISA_HARI, Tugas
from .prioritas import hitung_prioritas


def urutkan_prioritas(daftar_tugas: DaftarTugas) -> DaftarTugas:
    """
    Mengurutkan tugas berdasarkan skor prioritas tertinggi tanpa mengubah data awal.

    Tie-breaker: jika skor sama, tugas dengan sisa hari lebih sedikit dan ID lebih kecil
    ditempatkan lebih dahulu.
    """
    return tuple(
        sorted(
            daftar_tugas,
            key=lambda tugas: (
                -hitung_prioritas(tugas[IDX_SISA_HARI], tugas[4]),
                tugas[IDX_SISA_HARI],
                tugas[IDX_ID],
            ),
        )
    )


def urutkan_dengan_skor(daftar_tugas: DaftarTugas) -> Tuple[Tuple[Tugas, int], ...]:
    """Mengurutkan tugas sekaligus melampirkan skor prioritas masing-masing."""
    return tuple(
        map(
            lambda tugas: (tugas, hitung_prioritas(tugas[IDX_SISA_HARI], tugas[4])),
            urutkan_prioritas(daftar_tugas),
        )
    )
