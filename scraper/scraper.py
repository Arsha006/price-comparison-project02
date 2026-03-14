import psycopg2
from bs4 import BeautifulSoup

# Connect database
conn = psycopg2.connect(
    host="localhost",
    database="price_comparison",
    user="postgres",
    password="arsha123"
)

cur = conn.cursor()

# Store files and IDs
stores = [
    ("clones/amazon.html", 1),
    ("clones/flipkart.html", 2),
    ("clones/walmart.html", 3)
]

for file_path, store_id in stores:

    print("\nScraping store:", store_id)

    with open(file_path, "r", encoding="utf-8") as file:
        soup = BeautifulSoup(file, "html.parser")

    products = soup.find_all("div", class_="product")

    for item in products:

        name = item.find("h2", class_="product-name").text.strip()
        price = float(item.find("span", class_="price").text.strip())

        cur.execute(
            "SELECT id FROM products WHERE LOWER(name)=LOWER(%s)",
            (name,)
        )

        product = cur.fetchone()

        if product:

            product_id = product[0]

            cur.execute(
                """
                INSERT INTO prices (product_id, store_id, price)
                VALUES (%s,%s,%s)
                ON CONFLICT (product_id,store_id)
                DO UPDATE SET price = EXCLUDED.price;
                """,
                (product_id, store_id, price)
            )

            print("Inserted:", name, price)

        else:
            print("Product not found:", name)

conn.commit()
cur.close()
conn.close()