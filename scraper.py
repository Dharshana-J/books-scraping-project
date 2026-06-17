import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

base_url = "http://books.toscrape.com/catalogue/page-{}.html"

data = []

# We loop pages (20 pages × 10 books ≈ 200 books)
for page in range(1, 21):

    url = base_url.format(page)
    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        rating = book.p["class"][1]  # e.g. One, Two, Three

        data.append({
            "Title": title,
            "Price": price,
            "Rating": rating
        })

    print(f"Page {page} scraped")

    time.sleep(1)  # polite scraping

# Convert to DataFrame
df = pd.DataFrame(data)

# Save CSV
df.to_csv("books_200_records.csv", index=False)

print("Scraping completed!")
print(df.head())
print("Total records:", len(df))