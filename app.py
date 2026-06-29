from flask import Flask, render_template, request, send_file

from src.scraper import fetch_page
from src.parser import parse_products
from src.utils import save_products_to_csv, CSV_FILE

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    products = []
    error = None
    url = "https://books.toscrape.com/"

    if request.method == "POST":
        url = request.form.get("url", "").strip()

        try:
            html = fetch_page(url)
            products = parse_products(html)

            if products:
                save_products_to_csv(products)
            else:
                error = "No products found. Try https://books.toscrape.com/"
        except Exception as e:
            error = f"Error: {e}"

    return render_template("index.html", products=products, error=error, url=url)


@app.route("/download")
def download_csv():
    if not CSV_FILE.exists():
        return "CSV file not found. Extract products first.", 404

    return send_file(CSV_FILE, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)