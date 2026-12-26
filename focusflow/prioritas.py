"""
Modul prioritas.py — Pure function untuk menghitung skor prioritas tugas.

Aturan skor (Subbab 2.8):
    Skor Deadline:
        <= 1 hari  -> 5
        2-3 hari   -> 4
        4-7 hari   -> 3
        > 7 hari   -> 1

    Skor Kesulitan:
        Tinggi -> 3
        Sedang -> 2
        Rendah -> 1

    Skor Prioritas = Skor Deadline + Skor Kesulitan
"""

from typing import Tuple

from .data import DaftarTugas, IDX_KESULITAN, IDX_SISA_HARI, Tugas


def hitung_skor_deadline(sisa_hari: int) -> int:
    """Menghitung skor urgensi berdasarkan sisa hari menuju deadline."""
    if sisa_hari < 0:
        raise ValueError("Sisa hari menuju deadline tidak boleh negatif.")
    if sisa_hari <= 1:
        return 5
    if sisa_hari <= 3:
        return 4
    if sisa_hari <= 7:
        return 3
    return 1


def hitung_skor_kesulitan(kesulitan: str) -> int:
    """Menghitung skor beban upaya berdasarkan tingkat kesulitan tugas."""
    skor_map = (
        ("Tinggi", 3),
        ("Sedang", 2),
        ("Rendah", 1),
    )
    hasil = tuple(filter(lambda item: item[0] == kesulitan, skor_map))
    if not hasil:
        raise ValueError(f"Tingkat kesulitan tidak valid: {kesulitan!r}.")
    return hasil[0][1]


def hitung_prioritas(sisa_hari: int, kesulitan: str) -> int:
    """Menghitung skor prioritas total dari sisa hari dan tingkat kesulitan."""
    return hitung_skor_deadline(sisa_hari) + hitung_skor_kesulitan(kesulitan)


def hitung_semua_skor(daftar_tugas: DaftarTugas) -> Tuple[int, ...]:
    """Menghitung skor prioritas seluruh tugas menggunakan higher-order function map()."""
    return tuple(
        map(
            lambda tugas: hitung_prioritas(tugas[IDX_SISA_HARI], tugas[IDX_KESULITAN]),
            daftar_tugas,
        )
    )


def lampirkan_skor(daftar_tugas: DaftarTugas) -> Tuple[Tuple[Tugas, int], ...]:
    """Menghasilkan pasangan immutable (tugas, skor_prioritas) menggunakan map()."""
    return tuple(
        map(
            lambda tugas: (tugas, hitung_prioritas(tugas[IDX_SISA_HARI], tugas[IDX_KESULITAN])),
            daftar_tugas,
        )
    )
