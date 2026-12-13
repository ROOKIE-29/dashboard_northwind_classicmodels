# Dashboard Analisis Penjualan: Northwind & Classic Models

Satu aplikasi Streamlit dengan tiga halaman: **Overview**, **Dashboard Northwind**, **Dashboard Classic Models**.

## Struktur
```
app.py                      navigasi (st.navigation)
config.py                   identitas pengembang (ISI sebelum dikumpulkan) & warna grafik
db.py                       Engine SQLAlchemy per database + cache
ui.py                       helper tampilan
views/overview.py           halaman utama
views/northwind.py          dashboard database 1
views/classicmodels.py      dashboard database 2
sql/validasi_kpi.sql        SQL pembanding untuk menguji KPI
.streamlit/secrets.toml.example
```

## Menjalankan
1. Impor kedua database: `mysql -u root -p < northwind.sql` dan `mysql -u root -p < mysqlsampledatabase.sql` (classicmodels).
2. Buat user baca-saja untuk tiap database (`GRANT SELECT`), jangan memakai root.
3. Salin `.streamlit/secrets.toml.example` menjadi `.streamlit/secrets.toml` dan isi kredensial (bagian `[northwind]` dan `[classicmodels]`).
4. Isi identitas di `config.py`.
5. `python -m venv .venv`, aktifkan, lalu `pip install -r requirements.txt`.
6. `python -m streamlit run app.py`

## Pemenuhan persyaratan (per dashboard)
| Komponen | Northwind | Classic Models |
|---|---|---|
| KPI (min 3) | 5 | 5 |
| Visualisasi (min 3) | 7 (garis, batang, scatter, histogram) | 8 (garis, batang, heatmap, scatter, histogram) |
| Filter (min 2) | tanggal, negara, kategori, pegawai | tanggal, product line, negara, status |
| Tabel | ringkasan kategori, pelanggan teratas, ketepatan pengiriman + unduh CSV | ringkasan product line + unduh CSV |
| Insight (min 3) | tab *Insight*, dihitung otomatis dari data terfilter | idem |

## Catatan data
- Northwind: tabel `OrderDetail` tersedia, sehingga penjualan dihitung (`unitPrice × quantity × (1 − discount)`). `freight` tidak dijumlahkan dari baris detail.
- Dump `northwind.sql` memuat 5 `orderDate` bermasalah (pesanan 10618–10622, mis. `2007-08-01- 00:00:00.000`). Dashboard mengeluarkannya dari analisis dan menampilkan peringatan di sidebar bila ada.
- Classic Models: `payments` tidak punya `orderNumber`, sehingga penjualan dan pembayaran dua fakta terpisah.
- Jangan unggah `secrets.toml`.
