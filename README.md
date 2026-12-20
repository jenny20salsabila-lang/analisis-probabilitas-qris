# Analisis Probabilitas Keberhasilan Transaksi QRIS pada Percobaan Pertama di Lingkungan Kampus Telkom University

Program Python untuk menganalisis probabilitas keberhasilan transaksi QRIS pada percobaan pertama di lingkungan kampus Telkom University menggunakan pendekatan **Distribusi Binomial** dan statistik deskriptif. Proyek ini merupakan bagian dari Tugas Besar mata kuliah **Teori Peluang** di Fakultas Informatika, Telkom University.

## Ringkasan Data & Hasil
- **Jumlah Responden:** 60 mahasiswa
- **Total Transaksi Diamati:** 300 transaksi (5 transaksi per responden)
- **Transaksi Berhasil Langsung:** 223 transaksi
- **Peluang Sukses Empiris (p):** `0.7433` (74,33%)
- **Rata-rata (Mean):** `3.7167`
- **Varians Sampel:** `1.6980`
- **Simpangan Baku (Std Dev):** `1.3031`
- **Total Ruang Sampel n(S):** `32` urutan kemungkinan (2^5)

## Fitur Program
1. **Statistik Deskriptif:** Menghitung rata-rata, varians sampel, simpangan baku, dan peluang sukses empiris dari data survei.
2. **Ruang Sampel:** Menghitung ukuran ruang sampel untuk percobaan 5 transaksi per responden.
3. **Deteksi Anomali:** Mengidentifikasi kategori terkendala berat menggunakan metode **Z-Score** (|Z| > 2).
4. **Visualisasi Grafik:** Menghasilkan grafik batang distribusi frekuensi keberhasilan transaksi QRIS (`distribusi_qris.png`).

## Struktur File
- `program_qris.py` — Kode program utama analisis data dan visualisasi.
- `distribusi_qris.png` — Grafik batang distribusi keberhasilan transaksi QRIS (otomatis dibuat saat program dijalankan).

## Prasyarat & Cara Menjalankan
1. Pastikan **Python** sudah terinstal, lalu instal *library* yang dibutuhkan melalui terminal:
   ```bash
   pip install pandas numpy matplotlib scipy
   ```
2. Jalankan program melalui terminal:
   ```bash
   python program_qris.py
   ```
3. Output statistik akan tampil di terminal, dan grafik akan otomatis disimpan sebagai `distribusi_qris.png` di folder yang sama.

## Disusun Oleh
**Kelompok 5 — Kelas IT-49-01**  
S1 Information Technology, Fakultas Informatika, Telkom University
- **Jenny Salsabila** (`103032500122`)
- **Ranindya Amalia Syahira** (`103032500020`)
- **Ziazalfa Naylatusy Syarafah** (`103032500186`)
