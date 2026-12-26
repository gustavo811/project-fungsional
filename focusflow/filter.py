"""
Modul filter.py — Penyaringan tugas menggunakan currying dan partial application.
"""

from functools import partial
from typing import Callable

from .data import DaftarTugas, IDX_KESULITAN, IDX_MATA_KULIAH, IDX_STATUS, Tugas


def filter_by_status(status: str) -> Callable[[Tugas], bool]:
    """
    Pendekatan currying menggunakan closure untuk membuat predikat filter status.

    Contoh:
        tuple(filter(filter_by_status("Belum Selesai"), tugas_mahasiswa))
    """
    target = status.strip().lower()
    return lambda tugas: tugas[IDX_STATUS].strip().lower() == target


def cek_kategori(kategori: str, tugas: Tugas) -> bool:
    """Memeriksa kesesuaian mata kuliah atau kategori tugas (case-insensitive)."""
    return tugas[IDX_MATA_KULIAH].strip().lower() == kategori.strip().lower()


def filter_by_kategori(kategori: str) -> Callable[[Tugas], bool]:
    """
    Pendekatan partial application menggunakan functools.partial()
    untuk membuat fungsi predikat penyaring mata kuliah/kategori.
    """
    return partial(cek_kategori, kategori)


def cek_kesulitan(kesulitan: str, tugas: Tugas) -> bool:
    """Memeriksa kesesuaian tingkat kesulitan tugas (case-insensitive)."""
    return tugas[IDX_KESULITAN].strip().lower() == kesulitan.strip().lower()


def filter_by_kesulitan(kesulitan: str) -> Callable[[Tugas], bool]:
    """Membuat predikat filter tingkat kesulitan menggunakan functools.partial()."""
    return partial(cek_kesulitan, kesulitan)


def buat_filter_kategori(kategori: str) -> Callable[[DaftarTugas], DaftarTugas]:
    """Mengembalikan fungsi ter-curry yang menyaring satu DaftarTugas berdasarkan kategori."""
    predikat = filter_by_kategori(kategori)
    return lambda daftar_tugas: tuple(filter(predikat, daftar_tugas))


def saring_tugas(
    daftar_tugas: DaftarTugas,
    predikat: Callable[[Tugas], bool],
) -> DaftarTugas:
    """Higher-order function untuk menyaring daftar tugas berdasarkan predikat."""
    return tuple(filter(predikat, daftar_tugas))
