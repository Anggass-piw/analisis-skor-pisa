"""Perbandingan statistik skor PISA: Indonesia vs OECD dan negara pembanding."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import norm

ROOT = Path(__file__).resolve().parents[1]


def load_data(path=ROOT / "data/pisa_scores_oecd.csv"):
    return pd.read_csv(path)


def compare_to_reference(df, country="Indonesia", reference="OECD average", subject="Matematika"):
    sub = df[(df["subject"] == subject)].pivot(index="year", columns="country", values=["mean_score", "se"])
    rows = []
    for year in sorted(df["year"].unique()):
        c = sub.loc[year, ("mean_score", country)]; r = sub.loc[year, ("mean_score", reference)]
        sc = sub.loc[year, ("se", country)]; sr = sub.loc[year, ("se", reference)]
        diff = c - r; se_diff = np.sqrt(sc ** 2 + sr ** 2)
        z = diff / se_diff
        rows.append({"year": int(year), "score": round(float(c), 1), "reference": round(float(r), 1),
                     "diff": round(float(diff), 1), "z": round(float(z), 2), "p_two_sided": round(float(2 * (1 - norm.cdf(abs(z)))), 4),
                     "significant_05": bool(2 * (1 - norm.cdf(abs(z))) < 0.05)})
    return pd.DataFrame(rows)


def trend_stats(df, country="Indonesia", subject="Matematika"):
    sub = df[(df["country"] == country) & (df["subject"] == subject)].sort_values("year")
    slope, intercept = np.polyfit(sub["year"], sub["mean_score"], 1)
    return {"country": country, "subject": subject, "slope_per_year": round(float(slope), 2),
            "first_year": int(sub["year"].iloc[0]), "first_score": float(sub["mean_score"].iloc[0]),
            "last_year": int(sub["year"].iloc[-1]), "last_score": float(sub["mean_score"].iloc[-1])}


if __name__ == "__main__":
    df = load_data()
    for subject in ["Matematika", "Membaca", "Sains"]:
        print(trend_stats(df, subject=subject))
    print(compare_to_reference(df).to_string(index=False))
