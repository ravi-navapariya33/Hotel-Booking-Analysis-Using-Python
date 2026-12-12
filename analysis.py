"""Reproduce the notebook's core cleaning and cancellation analysis."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parent
def main():
    df = pd.read_csv(ROOT / "hotel_bookings 2.csv")
    print("Raw shape:", df.shape)
    df["reservation_status_date"] = pd.to_datetime(df["reservation_status_date"])
    df = df.drop(columns=["company", "agent"]).dropna()
    df = df[df["adr"] < 5000].copy()
    df["month"] = df["reservation_status_date"].dt.month
    out = ROOT / "outputs"
    out.mkdir(exist_ok=True)
    rates = df["is_canceled"].value_counts(normalize=True).sort_index()
    print("Cancellation proportions:", rates.to_dict())
    rates.to_csv(out / "cancellation_rates.csv")
    df.groupby("hotel")["is_canceled"].agg(["size","mean"]).to_csv(out / "hotel_summary.csv")
    sns.countplot(data=df, x="hotel", hue="is_canceled")
    plt.tight_layout()
    plt.savefig(out / "hotel_cancellations.png", dpi=150)
    plt.close()
    sns.countplot(data=df, x="month", hue="is_canceled")
    plt.tight_layout()
    plt.savefig(out / "monthly_cancellations.png", dpi=150)
    plt.close()
if __name__ == "__main__":
    main()
