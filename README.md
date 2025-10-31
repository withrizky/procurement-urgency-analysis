# Procurement Urgency Analysis

Proyek ini merupakan **pipeline analisis data pengadaan** yang dibangun menggunakan Python.  
Tujuannya adalah untuk menilai **tingkat urgensi pengadaan (procurement urgency)** berdasarkan berbagai faktor seperti stok barang, performa pemasok, waktu pengiriman, dan rencana anggaran.

Dengan analisis ini, tim pengadaan dapat menentukan prioritas pembelian secara lebih **data-driven dan efisien**, serta mengidentifikasi potensi risiko keterlambatan atau kekurangan stok.

---

## 🚀 Fitur Utama
- **Perhitungan Skor Urgensi:** Menentukan tingkat prioritas setiap item berdasarkan stok, keandalan pemasok, waktu pengiriman, dan bobot kategori.
- **Analisis Performa Pemasok:** Menghitung tingkat ketepatan waktu, rata-rata durasi pengiriman, dan skor performa gabungan tiap supplier.
- **Analisis Anggaran:** Menghubungkan data urgensi dengan rencana dan realisasi anggaran tiap kategori.
- **Visualisasi & Laporan:** (opsional) Menyediakan grafik dan laporan untuk mendukung pengambilan keputusan.

---

## 🧩 Teknologi yang Digunakan
- Python 3.10+
- Pandas → manipulasi dan analisis data
- NumPy → perhitungan statistik
- Matplotlib / Seaborn → visualisasi data
- OpenPyXL → membaca file Excel
- Python-dotenv → manajemen variabel lingkungan

---
# ⚙️ Cara Menjalankan
## 1️⃣ Clone repository
- git clone https://github.com/withrizky/procurement-urgency-analysis.git
- cd procurement-urgency-analysis

## 2️⃣ Buat virtual environment
- python -m venv venv
- source venv/bin/activate  # (Windows: venv\Scripts\activate)

## 3️⃣ Install dependensi
- pip install -r requirements.txt

## 4️⃣ Jalankan analisis
- python src/main.py
---
📊 Contoh Hasil Analisis
| item_name   | supplier_name      | urgency_score | priority_level |
| ----------- | ------------------ | ------------- | -------------- |
| Printer Ink | OfficeSupplies Co. | 0.82          | Tinggi         |
| Steel Rod   | IndoSteel Ltd.     | 0.95          | Kritis         |
| Paper A4    | PaperMax           | 0.21          | Rendah         |

---
💡 Rencana Pengembangan

- Menambahkan dashboard interaktif (misalnya dengan Streamlit atau FastAPI).

- Integrasi analisis prediktif untuk mendeteksi risiko keterlambatan.

- Menambahkan sistem notifikasi otomatis untuk item dengan urgensi tinggi.

- Ekspor laporan ke format PDF/Excel otomatis.
