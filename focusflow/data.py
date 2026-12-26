"""
Modul data.py — Model data immutable (nested tuple) dan data sampel awal FocusFlow.

Setiap tugas direpresentasikan sebagai tuple beranggotakan 6 elemen tetap:
    (id_tugas, nama_tugas, mata_kuliah, sisa_hari, kesulitan, status)
"""

from typing import Tuple

Tugas = Tuple[str, str, str, int, str, str]
DaftarTugas = Tuple[Tugas, ...]

# Indeks atribut tuple tugas (konstanta immutable)
IDX_ID = 0
IDX_NAMA = 1
IDX_MATA_KULIAH = 2
IDX_SISA_HARI = 3
IDX_KESULITAN = 4
IDX_STATUS = 5

# Nilai domain valid (immutable)
STATUS_BELUM_SELESAI = "Belum Selesai"
STATUS_SELESAI = "Selesai"
STATUS_VALID = (STATUS_BELUM_SELESAI, STATUS_SELESAI)
KESULITAN_VALID = ("Rendah", "Sedang", "Tinggi")

# Data sampel awal sesuai perancangan sistem (Subbab 3.3 & 3.7)
tugas_mahasiswa: DaftarTugas = (
    ("T001", "Laporan Praktikum", "Jaringan Komputer", 1, "Tinggi", "Belum Selesai"),
    ("T002", "Tugas Python", "Pemrograman Fungsional", 3, "Sedang", "Belum Selesai"),
    ("T003", "Presentasi", "Metode Penelitian", 2, "Tinggi", "Belum Selesai"),
    ("T004", "Rangkuman Materi", "Kecerdasan Buatan", 7, "Rendah", "Selesai"),
    ("T005", "Tugas Database", "Basis Data", 5, "Sedang", "Belum Selesai"),
)


def buat_tugas(
    id_tugas: str,
    nama_tugas: str,
    mata_kuliah: str,
    sisa_hari: int,
    kesulitan: str,
    status: str = STATUS_BELUM_SELESAI,
) -> Tugas:
    """Membentuk satu tuple tugas immutable baru."""
    return (
        id_tugas.strip(),
        nama_tugas.strip(),
        mata_kuliah.strip(),
        sisa_hari,
        kesulitan.strip(),
        status.strip(),
    )


def buat_id_baru(daftar_tugas: DaftarTugas) -> str:
    """Menghasilkan ID unik berikutnya (misal T006) tanpa mengubah data awal."""
    nomor_tertinggi = max(
        map(
            lambda t: int(t[IDX_ID][1:]) if t[IDX_ID].startswith("T") and t[IDX_ID][1:].isdigit() else 0,
            daftar_tugas,
        ),
        default=0,
    )
    return f"T{nomor_tertinggi + 1:03d}"


def tambah_tugas(daftar_tugas: DaftarTugas, tugas_baru: Tugas) -> DaftarTugas:
    """Menambahkan tugas baru dengan mengembalikan tuple baru (immutable)."""
    return daftar_tugas + (tugas_baru,)


def perbarui_status(
    daftar_tugas: DaftarTugas,
    id_tugas: str,
    status_baru: str,
) -> DaftarTugas:
    """Memperbarui status tugas berdasarkan ID dengan menghasilkan tuple baru."""
    return tuple(
        map(
            lambda t: (t[0], t[1], t[2], t[3], t[4], status_baru)
            if t[IDX_ID] == id_tugas
            else t,
            daftar_tugas,
        )
    )
