from scraper import fetch_page
from parser import parse_products
from utils import save_products_to_csv


def main():
    url = "https://books.toscrape.com/"

    html = fetch_page(url)
    products = parse_products(html)

    save_products_to_csv(products)

    print(f"{len(products)} products saved to data/products.csv")


if __name__ == "__main__":
    main()