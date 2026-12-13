import json

name = input("Name of product: ")
price = round(float(input("Price: ")), 2)
paid = input("Did you pay? (yes/no): ").strip().lower() == "yes"

product = {
  "name": f"{name}",
  "price": f"{price}",
  "paid": f"{paid}"
}

with open("product.json", "w", encoding="utf-8") as file:
  json.dump(product, file, indent=4)
