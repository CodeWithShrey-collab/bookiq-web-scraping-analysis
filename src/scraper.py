from bs4 import BeautifulSoup
import requests
import pandas as pd
import time
from pathlib import Path

BASE_DIR=Path(__file__).resolve().parents[1]

HTML_DIR=BASE_DIR/"htmls"
DATA_DIR=BASE_DIR/"data"

HTML_DIR.mkdir(exist_ok=True)
DATA_DIR.mkdir(exist_ok=True)

def download_pages():
    print("Downloading pages........")

    for i in range(1,51):
        url=f"https://books.toscrape.com/catalogue/page-{i}.html"

        response=requests.get(url)

        if response.status_code==200:
            with open(HTML_DIR/f"page{i}.html","w",encoding="utf-8")as f:
                f.write(response.text)

            print(f"Downloaded page{i} successfully")

        else:
            print(f"Failed downloading page{i}: {response.status_code}")

        time.sleep(1)

def extract_books():
    print("Extracting books......")

    all_books=[]
    for i in range(1,51):
        file_path=HTML_DIR/f"page{i}.html"

        with open(file_path,encoding="utf-8")as f:
            content=f.read()

        soup=BeautifulSoup(content,"html.parser")

        articles=soup.select("article.product_pod")

        for article in articles:
            title=article.find("h3").find("a")['title']

            price=article.select_one("p.price_color").get_text(strip=True)

            rating_element=article.select_one("p.star-rating")
            rating=rating_element['class'][1]

            availability=article.select_one("p.instock.availability").get_text(strip=True)

            product_url=article.find("h3").find("a")["href"]
            product_url="https://books.toscrape.com/catalogue/" +product_url

            image_url=article.select_one("img")["src"]
            image_url=image_url.replace("../", "https://books.toscrape.com/")

            all_books.append({"Book": title,
                "Price": price,
                "Rating": rating,
                "Availability": availability,
                "Product_URL": product_url,
                "Image_URL": image_url})
            
    df=pd.DataFrame(all_books)
    df.insert(0,"ID",range(1,len(df)+1))

    output_path=DATA_DIR/ "books_raw.csv"
    df.to_csv(output_path,index=False)

    print("Extraction completed")
    print("Shape:", df.shape)
    print("Saved to:", output_path)

    return df

if __name__=="__main__":
    download_pages()
    extract_books()