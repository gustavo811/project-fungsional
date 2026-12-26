# FocusFlow

**Sistem Pengelolaan dan Prioritas Tugas Mahasiswa Berbasis Pemrograman Fungsional**

Program CLI berbasis Python yang menerapkan paradigma pemrograman fungsional murni (*pure core*) untuk mengelola, menyaring, menganalisis, dan merekomendasikan urutan pengerjaan tugas mahasiswa.

## Prinsip & Teknik Fungsional yang Diterapkan

- **Pure Function**: `hitung_prioritas()`, `validasi_tugas()`, `hitung_statistik()`, dan seluruh fungsi inti bebas efek samping (tanpa I/O dan tanpa mutasi state luar).
- **Immutability**: Data tugas disimpan sebagai *nested tuple* (`tuple` beranggotakan 6 elemen: `ID, Nama, Mata Kuliah, Sisa Hari, Kesulitan, Status`). Pembaruan status dan penambahan tugas selalu menghasilkan tuple baru.
- **Higher-Order Function**: `map()`, `filter()`, `functools.reduce()`, dan `sorted()`.
- **Currying & Partial Application**: `filter_by_status()` (closure) dan `filter_by_kategori()` / `filter_by_kesulitan()` (`functools.partial`).
- **Lazy Evaluation**: Generator expression dan `itertools.islice()` pada `tugas_urgent()` dan `ambil_tugas_urgent()`.
- **Rekursi**: `hitung_tugas()`, `hitung_tugas_belum_selesai()`, dan `hitung_tugas_selesai()`.
- **Tanpa Class & Objek Buatan Sendiri**: Logika utama di `focusflow/` dan `main.py` tidak menggunakan `class` maupun variabel global yang *mutable*.

## Aturan Perhitungan Prioritas

```
Skor Prioritas = Skor Deadline + Skor Kesulitan
```

| Faktor | Kondisi | Skor |
|---|---|---:|
| Deadline | ≤ 1 hari | 5 |
| Deadline | 2–3 hari | 4 |
| Deadline | 4–7 hari | 3 |
| Deadline | > 7 hari | 1 |
| Kesulitan | Tinggi | 3 |
| Kesulitan | Sedang | 2 |
| Kesulitan | Rendah | 1 |

## Struktur Direktori

```
.
├── main.py                    # Impure Shell (antarmuka CLI)
├── focusflow/                 # Pure Core (fungsi-fungsi murni)
│   ├── __init__.py
│   ├── data.py                # Model data immutable & data sampel awal
│   ├── validasi.py            # Validasi data tugas
│   ├── prioritas.py           # Perhitungan skor prioritas
│   ├── filter.py              # Filter tugas (currying & partial)
│   ├── pengurutan.py          # Pengurutan prioritas tertinggi
│   ├── analisis.py            # Rekursi, statistik, & lazy evaluation
│   └── rekomendasi.py         # Rekomendasi tugas terbaik
├── tests/                     # Unit testing (unittest)
│   ├── __init__.py
│   ├── test_validasi.py
│   ├── test_prioritas.py
│   ├── test_filter.py
│   ├── test_pengurutan.py
│   └── test_analisis.py
├── README.md
└── requirements.txt
```

## Cara Menjalankan Program

Pastikan Python 3 sudah terpasang (tidak memerlukan pustaka eksternal).

```bash
python3 main.py
```

## Cara Menjalankan Unit Testing

```bash
python3 -m unittest discover -s tests -v
```

## Tim Penyusun

- Putu Bawa Givrant Januarta (202410370110474)
- Syauqi Iwan Faradiz (202410370110483)
- Lalu Fathan Ahmad Zikri (202410370110490)

Program Studi Informatika, Fakultas Teknik, Universitas Muhammadiyah Malang (2026).
