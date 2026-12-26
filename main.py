"""
main.py — Lapisan Luar (Impure Shell) FocusFlow berbasis CLI.

Seluruh logika pengolahan data dipanggil dari modul murni di dalam package `focusflow`
tanpa menggunakan class, objek buatan sendiri, maupun variabel global yang mutable.
"""

from focusflow import (
    IDX_ID,
    IDX_KESULITAN,
    IDX_MATA_KULIAH,
    IDX_NAMA,
    IDX_SISA_HARI,
    IDX_STATUS,
    KESULITAN_VALID,
    STATUS_BELUM_SELESAI,
    STATUS_SELESAI,
    STATUS_VALID,
    ambil_tugas_urgent,
    buat_id_baru,
    buat_tugas,
    filter_by_kategori,
    filter_by_kesulitan,
    filter_by_status,
    hitung_prioritas,
    hitung_skor_deadline,
    hitung_skor_kesulitan,
    hitung_statistik,
    kelompokkan_kesulitan,
    perbarui_status,
    rekomendasi_teratas,
    rekomendasi_tugas,
    saring_tugas,
    tambah_tugas,
    tugas_mahasiswa,
    urutkan_dengan_skor,
    validasi_tugas,
)
from focusflow.data import DaftarTugas


def tampilkan_garis(panjang: int = 92) -> None:
    """Mencetak garis pemisah tabel."""
    print("-" * panjang)


def tampilkan_tabel_tugas(daftar_tugas: DaftarTugas, tampilkan_skor: bool = False) -> None:
    """Menampilkan kumpulan tugas dalam format tabel rapi."""
    if not daftar_tugas:
        print("  (Tidak ada data tugas yang cocok.)")
        return

    lebar = 100 if tampilkan_skor else 92
    tampilkan_garis(lebar)
    if tampilkan_skor:
        print(
            f"{'ID':<6} {'Nama Tugas':<22} {'Mata Kuliah':<24} "
            f"{'Deadline':<10} {'Kesulitan':<10} {'Status':<14} {'Skor':>5}"
        )
    else:
        print(
            f"{'ID':<6} {'Nama Tugas':<22} {'Mata Kuliah':<24} "
            f"{'Deadline':<10} {'Kesulitan':<10} {'Status':<14}"
        )
    tampilkan_garis(lebar)

    for tugas in daftar_tugas:
        deadline_str = f"{tugas[IDX_SISA_HARI]} hari"
        baris = (
            f"{tugas[IDX_ID]:<6} {tugas[IDX_NAMA]:<22} {tugas[IDX_MATA_KULIAH]:<24} "
            f"{deadline_str:<10} {tugas[IDX_KESULITAN]:<10} {tugas[IDX_STATUS]:<14}"
        )
        if tampilkan_skor:
            skor = hitung_prioritas(tugas[IDX_SISA_HARI], tugas[IDX_KESULITAN])
            baris = f"{baris} {skor:>5}"
        print(baris)

    tampilkan_garis(lebar)


def tampilkan_menu() -> None:
    """Menampilkan menu utama FocusFlow."""
    print("\n" + "=" * 54)
    print("  FOCUSFLOW - Pengelolaan & Prioritas Tugas Mahasiswa")
    print("=" * 54)
    print("  1. Tampilkan seluruh daftar tugas")
    print("  2. Tambah tugas baru")
    print("  3. Perbarui status tugas (immutable)")
    print("  4. Filter tugas (status / mata kuliah / kesulitan)")
    print("  5. Urutkan tugas berdasarkan skor prioritas")
    print("  6. Tampilkan tugas mendekati deadline (urgent)")
    print("  7. Analisis kesulitan dan statistik tugas")
    print("  8. Rekomendasi tugas yang harus dikerjakan dahulu")
    print("  0. Keluar")
    print("=" * 54)


def proses_tambah_tugas(daftar_tugas: DaftarTugas) -> DaftarTugas:
    """Menangani input tugas baru dari pengguna dan memvalidasinya."""
    print("\n--- Tambah Tugas Baru ---")
    id_baru = buat_id_baru(daftar_tugas)
    print(f"ID Tugas Otomatis : {id_baru}")
    nama = input("Nama Tugas        : ")
    mata_kuliah = input("Mata Kuliah       : ")
    sisa_hari_raw = input("Sisa Hari Deadline: ").strip()

    try:
        sisa_hari = int(sisa_hari_raw)
    except ValueError:
        print("\n[Error] Sisa hari menuju deadline harus berupa bilangan bulat.")
        return daftar_tugas

    kesulitan = input(f"Kesulitan ({'/'.join(KESULITAN_VALID)}): ").strip().capitalize()
    status_input = input(f"Status (kosong = {STATUS_BELUM_SELESAI}): ").strip()
    status = status_input.title() if status_input else STATUS_BELUM_SELESAI

    tugas_baru = buat_tugas(id_baru, nama, mata_kuliah, sisa_hari, kesulitan, status)
    valid, pesan_error = validasi_tugas(tugas_baru)

    if not valid:
        print("\n[Validasi Gagal]")
        for pesan in pesan_error:
            print(f"  - {pesan}")
        return daftar_tugas

    daftar_baru = tambah_tugas(daftar_tugas, tugas_baru)
    print(f"\n[Sukses] Tugas {id_baru} '{tugas_baru[IDX_NAMA]}' berhasil ditambahkan.")
    return daftar_baru


def proses_perbarui_status(daftar_tugas: DaftarTugas) -> DaftarTugas:
    """Memperbarui status tugas dengan menghasilkan struktur tuple baru."""
    print("\n--- Perbarui Status Tugas ---")
    tampilkan_tabel_tugas(daftar_tugas)
    id_target = input("Masukkan ID tugas yang akan diperbarui: ").strip().upper()

    ditemukan = tuple(filter(lambda t: t[IDX_ID] == id_target, daftar_tugas))
    if not ditemukan:
        print(f"\n[Error] Tugas dengan ID '{id_target}' tidak ditemukan.")
        return daftar_tugas

    tugas_lama = ditemukan[0]
    status_sekarang = tugas_lama[IDX_STATUS]
    status_otomatis = (
        STATUS_SELESAI if status_sekarang == STATUS_BELUM_SELESAI else STATUS_BELUM_SELESAI
    )
    print(f"Status saat ini: {status_sekarang}")
    pilihan = input(
        f"Status baru ({'/'.join(STATUS_VALID)}, kosong = '{status_otomatis}'): "
    ).strip()
    status_baru = pilihan.title() if pilihan else status_otomatis

    if status_baru not in STATUS_VALID:
        print(f"\n[Error] Status tidak valid. Pilih salah satu dari: {', '.join(STATUS_VALID)}.")
        return daftar_tugas

    daftar_baru = perbarui_status(daftar_tugas, id_target, status_baru)
    print(
        f"\n[Sukses] Status tugas {id_target} diperbarui menjadi '{status_baru}' "
        "(data awal tetap immutable)."
    )
    return daftar_baru


def proses_filter_tugas(daftar_tugas: DaftarTugas) -> None:
    """Menyaring tugas berdasarkan pilihan kriteria menggunakan currying/partial."""
    print("\n--- Filter Tugas ---")
    print("  1. Berdasarkan Status (Belum Selesai / Selesai)")
    print("  2. Berdasarkan Mata Kuliah / Kategori")
    print("  3. Berdasarkan Tingkat Kesulitan (Rendah / Sedang / Tinggi)")
    pilihan = input("Pilih jenis filter (1-3): ").strip()

    if pilihan == "1":
        status = input(f"Masukkan status ({'/'.join(STATUS_VALID)}): ").strip()
        hasil = saring_tugas(daftar_tugas, filter_by_status(status))
        print(f"\nHasil Filter Status '{status}':")
        tampilkan_tabel_tugas(hasil, tampilkan_skor=True)
    elif pilihan == "2":
        kategori = input("Masukkan nama mata kuliah/kategori: ").strip()
        hasil = saring_tugas(daftar_tugas, filter_by_kategori(kategori))
        print(f"\nHasil Filter Mata Kuliah '{kategori}':")
        tampilkan_tabel_tugas(hasil, tampilkan_skor=True)
    elif pilihan == "3":
        kesulitan = input(f"Masukkan kesulitan ({'/'.join(KESULITAN_VALID)}): ").strip()
        hasil = saring_tugas(daftar_tugas, filter_by_kesulitan(kesulitan))
        print(f"\nHasil Filter Kesulitan '{kesulitan}':")
        tampilkan_tabel_tugas(hasil, tampilkan_skor=True)
    else:
        print("\n[Error] Pilihan filter tidak valid.")


def proses_urutkan_prioritas(daftar_tugas: DaftarTugas) -> None:
    """Menampilkan tugas terurut berdasarkan skor prioritas tertinggi."""
    print("\n--- Daftar Tugas Berdasarkan Prioritas Tertinggi ---")
    terurut = urutkan_dengan_skor(daftar_tugas)
    if not terurut:
        print("  (Daftar tugas kosong.)")
        return

    tampilkan_garis(105)
    print(
        f"{'No':<4} {'ID':<6} {'Nama Tugas':<22} {'Mata Kuliah':<24} "
        f"{'Deadline':<9} {'Kesulitan':<10} {'Status':<14} {'Rincian Skor'}"
    )
    tampilkan_garis(105)
    for nomor, (tugas, skor) in enumerate(terurut, start=1):
        skor_dl = hitung_skor_deadline(tugas[IDX_SISA_HARI])
        skor_ks = hitung_skor_kesulitan(tugas[IDX_KESULITAN])
        print(
            f"{nomor:<4} {tugas[IDX_ID]:<6} {tugas[IDX_NAMA]:<22} {tugas[IDX_MATA_KULIAH]:<24} "
            f"{tugas[IDX_SISA_HARI]:>2} hari   {tugas[IDX_KESULITAN]:<10} {tugas[IDX_STATUS]:<14} "
            f"{skor} ({skor_dl}+{skor_ks})"
        )
    tampilkan_garis(105)


def proses_tugas_urgent(daftar_tugas: DaftarTugas) -> None:
    """Menampilkan tugas mendesak (belum selesai & deadline <= 3 hari) secara lazy."""
    print("\n--- Tugas Mendekati Deadline (Urgent <= 3 Hari) ---")
    batas_raw = input("Batas hari (kosong = 3): ").strip()
    jumlah_raw = input("Maksimal tampil (kosong = semua): ").strip()

    try:
        batas_hari = int(batas_raw) if batas_raw else 3
        jumlah = int(jumlah_raw) if jumlah_raw else len(daftar_tugas)
        if batas_hari < 0 or jumlah < 0:
            raise ValueError
    except ValueError:
        print("\n[Error] Masukkan bilangan bulat non-negatif.")
        return

    urgent = ambil_tugas_urgent(daftar_tugas, jumlah=jumlah, batas_hari=batas_hari)
    tampilkan_tabel_tugas(urgent, tampilkan_skor=True)


def proses_analisis_statistik(daftar_tugas: DaftarTugas) -> None:
    """Menampilkan statistik tugas dan pengelompokan tingkat kesulitan."""
    print("\n--- Analisis & Statistik Tugas ---")
    statistik = dict(hitung_statistik(daftar_tugas))
    tampilkan_garis(50)
    print(f"  Total Tugas                : {statistik['total']}")
    print(f"  Tugas Selesai              : {statistik['selesai']}")
    print(f"  Tugas Belum Selesai        : {statistik['belum_selesai']}")
    print(f"  Mendekati Deadline (<=3 hr): {statistik['mendekati_deadline']}")
    print(f"  Kesulitan Tinggi           : {statistik['kesulitan_tinggi']}")
    print(f"  Kesulitan Sedang           : {statistik['kesulitan_sedang']}")
    print(f"  Kesulitan Rendah           : {statistik['kesulitan_rendah']}")
    tampilkan_garis(50)

    print("\nPengelompokan Berdasarkan Tingkat Kesulitan:")
    for level, kelompok in kelompokkan_kesulitan(daftar_tugas):
        nama_list = ", ".join(map(lambda t: f"{t[IDX_ID]} ({t[IDX_NAMA]})", kelompok))
        print(f"  - {level:<6}: {nama_list if nama_list else '(kosong)'}")


def proses_rekomendasi(daftar_tugas: DaftarTugas) -> None:
    """Menampilkan rekomendasi tugas terbaik untuk dikerjakan terlebih dahulu."""
    print("\n--- Rekomendasi Tugas ---")
    utama = rekomendasi_tugas(daftar_tugas)
    if utama is None:
        print("  Tidak ada rekomendasi tugas. Semua tugas telah selesai atau daftar kosong.")
        return

    skor_dl = hitung_skor_deadline(utama[IDX_SISA_HARI])
    skor_ks = hitung_skor_kesulitan(utama[IDX_KESULITAN])
    skor_total = skor_dl + skor_ks

    print(
        f"  Kerjakan terlebih dahulu: [{utama[IDX_ID]}] {utama[IDX_NAMA]} "
        f"({utama[IDX_MATA_KULIAH]})"
    )
    print(
        f"  Deadline: {utama[IDX_SISA_HARI]} hari | Kesulitan: {utama[IDX_KESULITAN]} | "
        f"Skor Prioritas: {skor_total} (Deadline {skor_dl} + Kesulitan {skor_ks})"
    )

    print("\nUrutan Lengkap Rekomendasi (Status: Belum Selesai):")
    tampilkan_tabel_tugas(rekomendasi_teratas(daftar_tugas), tampilkan_skor=True)


def jalankan_loop(daftar_tugas: DaftarTugas) -> None:
    """Menjalankan siklus menu CLI secara terstruktur tanpa variabel global mutable."""
    state_tugas = daftar_tugas

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (0-8): ").strip()

        if pilihan == "1":
            print("\n--- Seluruh Daftar Tugas ---")
            tampilkan_tabel_tugas(state_tugas, tampilkan_skor=True)
        elif pilihan == "2":
            state_tugas = proses_tambah_tugas(state_tugas)
        elif pilihan == "3":
            state_tugas = proses_perbarui_status(state_tugas)
        elif pilihan == "4":
            proses_filter_tugas(state_tugas)
        elif pilihan == "5":
            proses_urutkan_prioritas(state_tugas)
        elif pilihan == "6":
            proses_tugas_urgent(state_tugas)
        elif pilihan == "7":
            proses_analisis_statistik(state_tugas)
        elif pilihan == "8":
            proses_rekomendasi(state_tugas)
        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan FocusFlow. Semangat mengerjakan tugas!")
            break
        else:
            print("\n[Error] Pilihan menu tidak valid. Silakan masukkan angka 0-8.")


def main() -> None:
    """Titik masuk utama program FocusFlow."""
    jalankan_loop(tugas_mahasiswa)


if __name__ == "__main__":
    main()
