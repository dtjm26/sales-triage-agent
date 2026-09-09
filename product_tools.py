# Product lookup tool for Sales Triage Agent

import csv

def check_product(product_name):
    with open("products.csv", mode="r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Product"].lower() == product_name.lower():
                return {
                    "sku": row["SKU"],
                    "product": row["Product"],
                    "price": float(row["Price"]),
                    "stock": int(row["Stock"])
                }

            return {
                "found": False, 
                "message": "Product not found"
            } 

product = check_product("Product A")

print(product)