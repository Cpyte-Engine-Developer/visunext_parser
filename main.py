import json

import requests
from bs4 import BeautifulSoup


def save_html_pages() -> None:
    for i in range(1, 25):
        with open(f"html/{i}.html", "w") as f:
            html = requests.get("https://www.visunext.de/c/beamer/",
                params={"p": i}
            ).text
            f.write(html)


def parse_data() -> None:
    products = []

    for i in range(1, 25):
        with open(f"html/{i}.html") as f:
            soup = BeautifulSoup(f.read(), "lxml")

            product_elements = soup.find_all("a", class_="product-box")

            for product_element in product_elements:
                product_name = product_element.find("h2", class_="product-name").text
                product_desc = product_element.find("div", class_="product-description").text.strip()
                product_price = product_element.find("span", class_="product-price").text.strip()

                product_attr_names = []
                for product_attr_name in product_element.find_all("div", class_="top-attribute-group"):
                    product_attr_names.append(product_attr_name.text.strip())

                product_attr_options = []
                for product_attr_option in product_element.find_all("div", class_="top-attribute-option"):
                    product_attr_options.append(product_attr_option.text.strip())

                product_img_src = product_element.find("img", class_="product-image")["src"]

                products.append(
                    {
                        "name": product_name,
                        "desc": product_desc,
                        "price": product_price,
                        "attrs": dict(zip(product_attr_names, product_attr_options)),
                        "img": product_img_src
                    }
                )

    json.dump(products, open("product_data.json", "w"), indent=4, ensure_ascii=False)


def main():
    parse_data()


if __name__ == "__main__":
    main()
