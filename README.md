# analisis-skor-pisa

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Pendidikan-3B82F6?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Analisis skor PISA Indonesia dibanding rata-rata OECD dan negara pembanding: uji signifikansi perbedaan, tren linear, dan grafik interaktif Plotly.

![Preview analisis-skor-pisa](assets/preview.png)

## Struktur Proyek

```
analisis-skor-pisa/
├── .gitignore
├── requirements.txt
├── data/
│   ├── pisa_scores_oecd.csv
├── notebooks/
│   ├── trend_indonesia.ipynb
├── src/
│   ├── interactive_charts.py
│   ├── stats_compare.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/stats_compare.py
python src/interactive_charts.py
```

Grafik interaktif di `pisa_interaktif.html`; notebook di `notebooks/trend_indonesia.ipynb`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
