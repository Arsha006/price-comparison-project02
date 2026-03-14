from flask import Flask, jsonify, render_template
from flask_cors import CORS
import psycopg2

# Initialize Flask
app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static"
)
CORS(app)  # Allow JS fetch from browser

# Database connection
conn = psycopg2.connect(
    database="price_comparison",
    user="postgres",
    password="arsha123",
    host="localhost",
    port="5432"
)
cur = conn.cursor()

# Serve frontend
@app.route("/")
def home():
    return render_template("index.html")


# API route: search specific product
@app.route("/price/<product>")
def get_price(product):
    try:
        query = """
        SELECT products.name, stores.store_name, prices.price, prices.old_price, prices.store_url
        FROM prices
        JOIN products ON prices.product_id = products.id
        JOIN stores ON prices.store_id = stores.id
        WHERE products.name ILIKE %s
        """
        cur.execute(query, (f"%{product}%",))
        data = cur.fetchall()

        result = []
        for row in data:
            result.append({
                "product": row[0],
                "store": row[1],
                "price": float(row[2]),
                "old_price": float(row[3]),
                "store_url": row[4]
            })

        return jsonify(result)

    except Exception as e:
        conn.rollback()
        return jsonify({"error": str(e)})


# API route: get all products for homepage
@app.route("/all_products")
def all_products():
    try:
        query = """
        SELECT products.name, stores.store_name, prices.price, prices.old_price, prices.store_url
        FROM prices
        JOIN products ON prices.product_id = products.id
        JOIN stores ON prices.store_id = stores.id
        ORDER BY products.name
        """
        cur.execute(query)
        data = cur.fetchall()

        result = []
        for row in data:
            result.append({
                "product": row[0],
                "store": row[1],
                "price": float(row[2]),
                "old_price": float(row[3]),
                "store_url": row[4]
            })

        return jsonify(result)

    except Exception as e:
        conn.rollback()
        return jsonify({"error": str(e)})


if __name__ == "__main__":
    app.run(debug=True)