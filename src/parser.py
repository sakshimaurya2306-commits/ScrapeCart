import re
from bs4 import BeautifulSoup

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}

CURRENCY_RATES = {
    "₹": 1,
    "Rs": 1,
    "INR": 1,
    "$": 83,
    "USD": 83,
    "£": 105,
    "GBP": 105,
    "€": 90,
    "EUR": 90,
}


def convert_price_to_inr(price_text):
    price_text = price_text.replace("Â£", "£")
    price_text = price_text.replace(",", "").strip()

    amount_match = re.search(r"\d+(\.\d+)?", price_text)

    if not amount_match:
        return "N/A"

    amount = float(amount_match.group())

    currency = "₹"

    for symbol in CURRENCY_RATES:
        if symbol in price_text:
            currency = symbol
            break

    inr_amount = amount * CURRENCY_RATES[currency]

    return f"₹{inr_amount:.2f}"


def parse_products(html):
    soup = BeautifulSoup(html, "html.parser")
    product_cards = soup.select("article.product_pod")

    products = []

    for card in product_cards:
        title_tag = card.select_one("h3 a")
        price_tag = card.select_one(".price_color")
        availability_tag = card.select_one(".availability")
        rating_tag = card.select_one(".star-rating")

        if not title_tag or not price_tag:
            continue

        original_price = price_tag.get_text(strip=True)
        price_in_inr = convert_price_to_inr(original_price)

        rating = "N/A"

        if rating_tag:
            rating_classes = rating_tag.get("class", [])
            for class_name in rating_classes:
                if class_name in RATING_MAP:
                    rating = RATING_MAP[class_name]

        product = {
            "name": title_tag.get("title", "N/A"),
            "price": price_in_inr,
            "original_price": original_price,
            "rating": rating,
            "availability": availability_tag.get_text(strip=True) if availability_tag else "N/A",
        }

        products.append(product)

    return products