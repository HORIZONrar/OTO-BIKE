# Oto-Bike — tahap 1

Aplikasi Python dan Streamlit dengan UI berbahasa Indonesia, mengikuti referensi hijau tua, putih, dan krem. Tidak menggunakan React, Next.js, atau backend JavaScript.

## Menjalankan

Gunakan Python 3.11 atau lebih baru. Buka terminal di folder proyek ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

Jika aktivasi PowerShell dibatasi, gunakan `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`, lalu `.\.venv\Scripts\python.exe -m streamlit run app.py`.

## Pembaruan 22 November 2026

Desain mengikuti gambar Student motorcycle finder. Tiga ilustrasi lokal berada di assets/. Atur harga baru, tahun, bujet, kepemilikan, dan jarak, lalu pilih Perbarui hasil. Simpan kartu untuk membandingkan hingga tiga catatan dan mengunduh tabel CSV. Checklist pembelian tersimpan selama sesi.

## Struktur

- `app.py`: navigasi, filter, pagination, daftar tersimpan, perbandingan, panduan.
- `utils/data_loader.py`: validasi CSV dan filter; path relatif terhadap proyek.
- `utils/components.py`: kartu dan ilustrasi dekoratif.
- `utils/styles.py`: CSS responsif.
- `utils/predictor.py`: loader joblib untuk tahap berikutnya.
- `.streamlit/config.toml`: konfigurasi tema.
- `BIKE_DETAILS.csv`: dataset asli, tidak diubah.
- `model_harga_motor.pkl`: model asli, tidak diubah atau dilatih ulang.

## Batasan dan keputusan data

Harga ditampilkan dalam INR berdasarkan asumsi proyek awal. CSV tidak menyertakan metadata mata uang; verifikasi terhadap sumber dataset sebelum analisis akhir. Panel pengaturan menyediakan simulasi IDR dengan kurs yang dapat diubah, bukan kurs terkini. Formulir bujet mengikuti mata uang tampilan. Tampilan awal memakai simulasi rupiah pada Rp180 per INR, dengan bujet Rp25.000.000. Buka panel samping untuk mengubah mata uang atau kurs. Harga ex-showroom bukan harga transaksi pemilik sebelumnya; nilai kosong tidak diimputasi. Status kepemilikan diterjemahkan sebagai pemilik pertama/kedua, bukan jumlah pengguna sebelumnya.

Semua motor berasal dari CSV. Ilustrasi adalah dekorasi, bukan foto unit. Tidak ada klaim kondisi mesin atau efisiensi bahan bakar yang tidak didukung data. Daftar tersimpan hanya bertahan dalam sesi Streamlit. Data tidak menunjukkan stok atau penawaran pasar aktif.

Tahap ini menyediakan pencarian, filter, urutan, pagination, simpan, dan perbandingan data sederhana. SAW dan prediksi belum diaktifkan. Implementasi lama menebak encoding/urutan fitur dan menambahkan rentang ±15% tanpa validasi; perilaku tersebut tidak dipakai. Tahap berikutnya memerlukan konfirmasi fitur, preprocessing, versi scikit-learn saat pelatihan, serta kriteria dan bobot SAW.


## SPK-DATAMINING_KELOMPOK10

[Notebook Data Mining dan SPK Kelompok 10](DATA_MINING_%26_SPK_KELOMPOK_10.ipynb)
