"""Grafik interaktif tren PISA Indonesia vs OECD dan negara pembanding."""
from pathlib import Path
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from stats_compare import load_data

ROOT = Path(__file__).resolve().parents[1]
SUBJECTS = ["Matematika", "Membaca", "Sains"]
COUNTRIES = ["Indonesia", "OECD average", "Singapura", "Vietnam", "Brasil"]


def build_chart(out=ROOT / "pisa_interaktif.html"):
    df = load_data()
    fig = make_subplots(rows=1, cols=3, subplot_titles=SUBJECTS)
    for col, subject in enumerate(SUBJECTS, start=1):
        for country in COUNTRIES:
            sub = df[(df["subject"] == subject) & (df["country"] == country)].sort_values("year")
            dashed = dict(dash="dash") if country == "OECD average" else {}
            fig.add_trace(go.Scatter(x=sub["year"], y=sub["mean_score"], name=country, mode="lines+markers",
                                     line=dict(width=3 if country == "Indonesia" else 1.6, **dashed),
                                     showlegend=(col == 1)), row=1, col=col)
        fig.update_yaxes(title_text="Skor rata-rata" if col == 1 else None, row=1, col=col)
    fig.update_layout(title="Tren Skor PISA Indonesia dan Negara Pembanding (2000-2022)", height=520, template="plotly_white")
    fig.write_html(out, include_plotlyjs="cdn")
    return out


if __name__ == "__main__":
    print("grafik interaktif:", build_chart())
