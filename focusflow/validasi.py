"""
Modul validasi.py — Pure function untuk memvalidasi kelengkapan dan kebenaran data tugas.
"""

from typing import Tuple

from .data import (
    IDX_ID,
    IDX_KESULITAN,
    IDX_MATA_KULIAH,
    IDX_NAMA,
    IDX_SISA_HARI,
    IDX_STATUS,
    KESULITAN_VALID,
    STATUS_VALID,
    Tugas,
)


def validasi_tugas(tugas: Tugas) -> Tuple[bool, Tuple[str, ...]]:
    """
    Memvalidasi satu tuple tugas.

    Mengembalikan pasangan (valid, daftar_pesan_error) tanpa efek samping.
    """
    if not isinstance(tugas, tuple) or len(tugas) != 6:
        return (False, ("Data tugas harus berupa tuple beranggotakan 6 elemen.",))

    pesan_error = (
        ("ID tugas tidak boleh kosong.",)
        if not isinstance(tugas[IDX_ID], str) or not tugas[IDX_ID].strip()
        else ()
    ) + (
        ("Nama tugas tidak boleh kosong.",)
        if not isinstance(tugas[IDX_NAMA], str) or not tugas[IDX_NAMA].strip()
        else ()
    ) + (
        ("Mata kuliah atau kategori tidak boleh kosong.",)
        if not isinstance(tugas[IDX_MATA_KULIAH], str) or not tugas[IDX_MATA_KULIAH].strip()
        else ()
    ) + (
        ("Sisa hari menuju deadline harus berupa bilangan bulat dan tidak boleh negatif.",)
        if isinstance(tugas[IDX_SISA_HARI], bool)
        or not isinstance(tugas[IDX_SISA_HARI], int)
        or tugas[IDX_SISA_HARI] < 0
        else ()
    ) + (
        (f"Tingkat kesulitan harus salah satu dari: {', '.join(KESULITAN_VALID)}.",)
        if tugas[IDX_KESULITAN] not in KESULITAN_VALID
        else ()
    ) + (
        (f"Status harus salah satu dari: {', '.join(STATUS_VALID)}.",)
        if tugas[IDX_STATUS] not in STATUS_VALID
        else ()
    )

    return (len(pesan_error) == 0, pesan_error)


def validasi_data_tugas(
    id_tugas: str,
    nama_tugas: str,
    mata_kuliah: str,
    sisa_hari: int,
    kesulitan: str,
    status: str,
) -> Tuple[bool, Tuple[str, ...]]:
    """Membungkus validasi komponen tugas sebelum dibentuk menjadi tuple akhir."""
    return validasi_tugas((id_tugas, nama_tugas, mata_kuliah, sisa_hari, kesulitan, status))
