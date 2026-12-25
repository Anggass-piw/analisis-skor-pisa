# analisis-skor-pisa

Analisis skor PISA Indonesia dibanding rata-rata OECD dan negara pembanding: uji signifikansi perbedaan, tren linear, dan grafik interaktif Plotly.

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
