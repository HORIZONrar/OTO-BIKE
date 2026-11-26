# Oto-Bike · Data Mining dan SPK Kelompok 10

Aplikasi Streamlit untuk memilih motor bekas dari BIKE_DETAILS.csv. Cari berdasarkan bujet, tahun, kepemilikan, harga baru, dan kilometer. Simpan pilihan selama sesi, bandingkan hingga tiga motor, atau ekspor tabel ke CSV.

## Menjalankan aplikasi

Untuk Windows dengan lingkungan proyek yang sudah disiapkan, klik dua kali Jalankan-OtoBike.cmd. Untuk instalasi pertama, gunakan Python 3.11 atau 3.12 dan jalankan dari direktori proyek.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## Rekomendasi

Katalog dibuka dengan urutan **Tahun terbaru**. Untuk memakai SAW, pilih **Sesuai prioritas saya** pada menu **Urutkan hasil**, lalu pilih prioritas. Pencarian, filter, dan perbandingan dapat dipakai secara terpisah.

Setelah penyaringan, aplikasi menghapus alternatif identik berdasarkan nama, harga jual, tahun, kilometer, dan kepemilikan. Urutan Rekomendasi SAW mengikuti metode akhir pada notebook dengan usia motor relatif terhadap tahun acuan 2026. Harga, usia ditambah satu, kilometer, dan jumlah pemilik masing-masing dinormalisasi menggunakan nilai minimum dibagi nilai alternatif. Jika minimum kilometer nol, semua nilai kilometer ditambah satu sebelum normalisasi. Bobot dasar memakai 40%, 25%, 25%, dan 10%. Pemilihan prioritas mengubah bobot sesuai skenario notebook.

## Prediksi harga

Pipeline Linear Regression dalam model_harga_motor.pkl dijalankan dengan joblib dan scikit-learn 1.6.1. Pengguna mengisi model kendaraan, tahun, kilometer, kepemilikan, dan jenis penjual. Harga baru opsional. Jika kosong, transformer PriceImputer menggunakan median data latihan sesuai model kendaraan, kemudian merek, kemudian median global. Target model dalam INR dan disajikan dalam rupiah simulasi dengan kurs tetap Rp180 per INR. Estimasi mencerminkan data historis.

[Notebook Data Mining dan SPK Kelompok 10](DATA_MINING_%26_SPK_KELOMPOK_10.ipynb)

## Foto katalog

Foto disimpan di `assets/`. Pemetaan model, kredit fotografer, tautan sumber, dan lisensi tiap foto tercatat di [foto_motor.json](assets/foto_motor.json). Label pada kartu menunjukkan apakah foto mewakili model, seri, atau contoh jenis motor. Buka **Detail catatan** untuk melihat motor yang difoto dan kreditnya.
