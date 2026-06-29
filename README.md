# SkillCraft Technology Internship - Task 4

## ScrapeCart: Product Information Extractor

This project is developed as **Task 4 of the SkillCraft Technology Internship**.

ScrapeCart is a web scraping application that extracts product information from an online e-commerce catalog page and stores the extracted data in a structured CSV file.

The application extracts details such as:

- Product name
- Product price
- Product rating
- Product availability

It also provides a modern glassmorphism-style web interface where users can enter a website URL, view extracted products, and download the data as a CSV file.

## Task Description

Create a program that extracts product information, such as names, prices, and ratings, from an online e-commerce website and stores the data in a structured format like a CSV file.

## Project Name

```text
ScrapeCart
```

## Objective

The objective of this task is to build a web scraping application that can collect product details from an online shopping/catalog website and save them in CSV format for further use or analysis.

## Demo Website Used

For demonstration and testing, this project uses:

```text
https://books.toscrape.com/
```

This is a practice website designed for web scraping.

## Features

- Extracts product names
- Extracts product prices
- Converts prices into Indian Rupees
- Extracts product ratings
- Extracts product availability status
- Displays extracted products on a web page
- Saves extracted data into a CSV file
- Allows CSV file download
- Includes a glassmorphism user interface

## Technologies Used

- Python
- Flask
- BeautifulSoup
- Requests
- Pandas
- HTML
- CSS

## Folder Structure

```text
product-scraper/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   └── products.csv
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── scraper.py
│   ├── parser.py
│   └── utils.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css


```

## How It Works

1. The user enters a product listing URL in the web interface.
2. The Flask application sends the URL to the scraper.
3. The scraper fetches the HTML content of the webpage.
4. BeautifulSoup parses the HTML content.
5. Product details such as name, price, rating, and availability are extracted.
6. Prices are converted into Indian Rupees.
7. The extracted data is displayed on the web page.
8. The data is saved into a CSV file.
9. The user can download the CSV file.

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

Start the Flask application:

```bash
python app.py
```

Open the following URL in your browser:

```text
http://127.0.0.1:5000
```

## Test URL

Use this URL for testing:

```text
https://books.toscrape.com/
```

You can also test with category pages:

```text
https://books.toscrape.com/catalogue/category/books/science-fiction_16/index.html
```

## Output

The extracted data is stored in:

```text
data/products.csv
```

Example output:

```csv
name,price,original_price,rating,availability
A Light in the Attic,₹5362.35,£51.77,3,In stock
Tipping the Velvet,₹5543.25,£53.65,1,In stock
```

## Screenshot

## ScrapeCart Screenshot

![ScrapeCart Screenshot](screenshots/screenshot.jpeg)

## Important Note

This project is created for educational and internship task submission purposes.

Different real-world e-commerce websites have different HTML structures, so the parser may need to be customized for each website. Some websites may also block scraping or load data dynamically using JavaScript.

For this task, `books.toscrape.com` is used because it is a safe and legal practice website for web scraping.

## Author
Sakshi Ramakabal Maurya B.Tech in Information Technology at K.j. Somaiya institute of technology
