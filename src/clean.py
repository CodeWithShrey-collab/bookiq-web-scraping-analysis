import pandas as pd
from pathlib import Path

BASE_DIR=Path(__file__).resolve().parents[1]

DATA_DIR=BASE_DIR/"data"
OUTPUT_DIR=BASE_DIR/"outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

RAW_FILE=DATA_DIR/"books_raw.csv"
CLEAN_FILE=DATA_DIR/"books_clean.csv"

def clean_books():
    print("Cleaning books data.....")

    df=pd.read_csv(RAW_FILE)

    print("Raw Shape:",df.shape)

    #Removing Duplicates
    df=df.drop_duplicates()

    #Cleaning price to get only numerical value instead getting with chars
    df["Price"]=(df["Price"].astype(str).str.replace("£", "", regex=False).str.replace("Â", "", regex=False))

    df["Price"]=pd.to_numeric(df["Price"],errors="coerce")

    rating_map={
        "One":1,
        "Two":2,
        "Three":3,
        "Four":4,
        "Five":5
    }

    df["Rating"]=df["Rating"].map(rating_map)

    df["Availability"]=df["Availability"].str.strip()

    df["In Stock"]=df["Availability"].str.contains("In stock",case=False,na=False)

    df["Book"]=df["Book"].fillna("Unkown Book")
    df["Availability"]=df["Availability"].fillna("Unkown")
    df["Rating"]=df["Rating"].fillna(0).astype(int)

    df=df.sort_values("ID")

    df.to_csv(CLEAN_FILE,index=False)

    print("Cleaning Completed")
    print("Clean Shape:",df.shape)
    print("Saved to:",CLEAN_FILE)

    return df

if __name__=="__main__":
    clean_books()