"""
Modul analisis.py — Analisis statistik, rekursi struktural, dan lazy evaluation.
"""

from functools import reduce
from itertools import islice
from typing import Iterator, Tuple

from .data import (
    DaftarTugas,
    IDX_KESULITAN,
    IDX_SISA_HARI,
    IDX_STATUS,
    STATUS_BELUM_SELESAI,
    STATUS_SELESAI,
    Tugas,
)


def hitung_tugas(daftar_tugas: DaftarTugas) -> int:
    """Menghitung total jumlah tugas secara rekursif (base case & recursive case)."""
    if not daftar_tugas:
        return 0
    return 1 + hitung_tugas(daftar_tugas[1:])


def hitung_tugas_belum_selesai(daftar_tugas: DaftarTugas) -> int:
    """Menghitung jumlah tugas berstatus 'Belum Selesai' secara rekursif."""
    if not daftar_tugas:
        return 0
    tambah = 1 if daftar_tugas[0][IDX_STATUS] == STATUS_BELUM_SELESAI else 0
    return tambah + hitung_tugas_belum_selesai(daftar_tugas[1:])


def hitung_tugas_selesai(daftar_tugas: DaftarTugas) -> int:
    """Menghitung jumlah tugas berstatus 'Selesai' secara rekursif."""
    if not daftar_tugas:
        return 0
    tambah = 1 if daftar_tugas[0][IDX_STATUS] == STATUS_SELESAI else 0
    return tambah + hitung_tugas_selesai(daftar_tugas[1:])


def tugas_urgent(
    daftar_tugas: DaftarTugas,
    batas_hari: int = 3,
) -> Iterator[Tugas]:
    """
    Lazy evaluation menggunakan generator expression untuk menghasilkan tugas
    yang belum selesai dengan tenggat waktu <= batas_hari secara bertahap.
    """
    return (
        tugas
        for tugas in daftar_tugas
        if tugas[IDX_SISA_HARI] <= batas_hari and tugas[IDX_STATUS] == STATUS_BELUM_SELESAI
    )


def ambil_tugas_urgent(
    daftar_tugas: DaftarTugas,
    jumlah: int,
    batas_hari: int = 3,
) -> DaftarTugas:
    """Mengambil maksimal `jumlah` tugas mendesak secara malas dengan itertools.islice()."""
    return tuple(islice(tugas_urgent(daftar_tugas, batas_hari), jumlah))


def kelompokkan_kesulitan(
    daftar_tugas: DaftarTugas,
) -> Tuple[Tuple[str, DaftarTugas], ...]:
    """Mengelompokkan tugas berdasarkan tingkat kesulitan secara immutable."""
    tingkat = ("Tinggi", "Sedang", "Rendah")
    return tuple(
        map(
            lambda level: (
                level,
                tuple(filter(lambda tugas: tugas[IDX_KESULITAN] == level, daftar_tugas)),
            ),
            tingkat,
        )
    )


def hitung_statistik(
    daftar_tugas: DaftarTugas,
    batas_urgent: int = 3,
) -> Tuple[Tuple[str, int], ...]:
    """
    Menghitung statistik tugas menggunakan reduce(), rekursi, dan lazy generator.

    Mengembalikan tuple pasangan immutable:
        (
            ("total", ...),
            ("selesai", ...),
            ("belum_selesai", ...),
            ("mendekati_deadline", ...),
            ("kesulitan_tinggi", ...),
            ("kesulitan_sedang", ...),
            ("kesulitan_rendah", ...),
        )
    """
    total = reduce(lambda acc, _: acc + 1, daftar_tugas, 0)
    selesai = hitung_tugas_selesai(daftar_tugas)
    belum_selesai = hitung_tugas_belum_selesai(daftar_tugas)
    mendekati_deadline = reduce(
        lambda acc, _: acc + 1,
        tugas_urgent(daftar_tugas, batas_urgent),
        0,
    )
    kelompok = kelompokkan_kesulitan(daftar_tugas)

    return (
        ("total", total),
        ("selesai", selesai),
        ("belum_selesai", belum_selesai),
        ("mendekati_deadline", mendekati_deadline),
        ("kesulitan_tinggi", hitung_tugas(kelompok[0][1])),
        ("kesulitan_sedang", hitung_tugas(kelompok[1][1])),
        ("kesulitan_rendah", hitung_tugas(kelompok[2][1])),
    )
