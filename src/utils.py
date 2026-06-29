from pathlib import Path

import pandas as pd

DATA_DIR = Path("data")
CSV_FILE = DATA_DIR / "products.csv"


def save_products_to_csv(products):
    DATA_DIR.mkdir(exist_ok=True)

    df = pd.DataFrame(products)
    df.to_csv(CSV_FILE, index=False, encoding="utf-8")