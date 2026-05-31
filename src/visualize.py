import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = OUTPUT_DIR / "charts"

CHART_DIR.mkdir(parents=True, exist_ok=True)

CLEAN_FILE = DATA_DIR / "books_clean.csv"

def create_charts():
    print("Creating charts.....")

    df=pd.read_csv(CLEAN_FILE)

    rating_count=df["Rating"].value_counts().sort_index()

    plt.figure()
    plt.bar(rating_count.index,rating_count.values)
    plt.xlabel("Rating")
    plt.ylabel("Number of Books")
    plt.title("Rating Distribution")
    plt.savefig(CHART_DIR/"rating_distribution.png")
    plt.close()

    avg_price=df.groupby("Rating")["Price"].mean()

    plt.figure()
    plt.plot(avg_price.index,avg_price.values,marker="o")
    plt.xlabel("Rating")
    plt.ylabel("Average Price")
    plt.title("Average Price by Rating")
    plt.savefig(CHART_DIR/"avg_price_by_rating.png")
    plt.close()

    plt.figure()
    plt.hist(df["Price"],bins=20)
    plt.xlabel("Price")
    plt.ylabel("Number of Books")
    plt.title("Price Distribution")
    plt.savefig(CHART_DIR/"price_distribution.png")
    plt.close()

    print("Charts saved successfully!")

if __name__=="__main__":
    create_charts()