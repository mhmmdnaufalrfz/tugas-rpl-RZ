# tugas-rpl-RZ
deksripsi
# SPK Pemilihan Supplier Bahan Baku Terbaik (Metode AHP)

Repositori ini berisi dokumentasi pemodelan UML, referensi desain, dan kerangka implementasi awal untuk tugas Rekayasa Perangkat Lunak (RPL) **Sistem Pendukung Keputusan (SPK) Pemilihan Supplier Bahan Baku Terbaik Menggunakan Metode AHP**.

## Anggota Kelompok
- **Muhammad Iqmal Rahadiana Indra** (NIM: 202343501939)
- **Fatmawati Marasabessy** (NIM: 202343501951)
- **Muhammad Naufal Rafsanjani** (NIM: 202343501958)

## Tautan Terkait
- **Figma:** https://www.figma.com/make/gqsKA0LmiuswKASCf72khz/Tugas-RPL-IQMAL%20FATMAWATI%20NAUFAL?fullscreen=1&t=un4xfAEp1WqmoGMU-1&code-node-id=0-6
- **GitHub:** https://github.com/mhmmdnaufalrfz/tugas-rpl-RZ

## Struktur Folder yang Disarankan
- `docs/` — Dokumen PDF tugas RPL dan ekspor diagram UML (Use Case, Activity, Sequence, State Machine, Class, Object, Deployment)
- `design/` — Catatan alur antarmuka dan tautan prototipe Figma
- `src/` — Kerangka kode logika AHP & pemeringkatan supplier
- `README.md` — Ringkasan proyek

## Ruang Lingkup Pemodelan UML
- **Aktor:** Pengguna (User) dan Administrator (Admin Pengadaan)
- **Proses Utama:** Login, kelola data supplier & kriteria, input matriks perbandingan berpasangan (skala Saaty 1–9), hitung bobot (normalisasi & vektor eigen), uji konsistensi (CR <= 0.1), hitung skor akhir & ranking, serta ekspor laporan (`laporan_spk.pdf`)
