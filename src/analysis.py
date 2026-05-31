import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

CLEAN_FILE = DATA_DIR / "books_clean.csv"

def analyze_books():
    print("Analyzing books.....")

    df=pd.read_csv(CLEAN_FILE)

    summary={
        "Total Books": len(df),
        "Average Price": round(df["Price"].mean(), 2),
        "Minimum Price": round(df["Price"].min(), 2),
        "Maximum Price": round(df["Price"].max(), 2),
        "Average Rating": round(df["Rating"].mean(), 2),
        "Books In Stock": df["In Stock"].sum()
    }

    summary_df = pd.DataFrame(list(summary.items()), columns=["Metric", "Value"])
    summary_df.to_csv(OUTPUT_DIR / "summary.csv", index=False)

    rating_count=df["Rating"].value_counts().sort_index().reset_index()
    rating_count.columns=["Rating","Book_Count"]
    rating_count.to_csv(OUTPUT_DIR / "rating_count.csv", index=False)

    avg_price_by_rating = (
        df.groupby("Rating")["Price"]
        .mean()
        .round(2)
        .reset_index()
    )

    avg_price_by_rating.columns = ["Rating", "Average_Price"]
    avg_price_by_rating.to_csv(OUTPUT_DIR / "avg_price_by_rating.csv", index=False)

    top_expensive = df.sort_values("Price", ascending=False).head(10)
    top_expensive.to_csv(OUTPUT_DIR / "top_10_expensive_books.csv", index=False)

    top_rated_cheap = (
        df[df["Rating"] >= 4]
        .sort_values(["Rating", "Price"], ascending=[False, True])
        .head(10)
    )
    top_rated_cheap.to_csv(OUTPUT_DIR / "top_rated_cheap_books.csv", index=False)

    print("Analysis completed")
    print("Files saved in outputs folder")

    print("\nSummary:")
    print(summary_df)

    return df


if __name__ == "__main__":
    analyze_books()

