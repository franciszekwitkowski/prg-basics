price_list = {
   'T-shirt': 19.99,
   'Jeans': 49.99,
   'Jacket': 89.99,
   'Sneakers': 59.99,
   'Hat': 15.99
}

total_value = 0

for product, price in price_list.items():
  print(f"{product}: {price}")
  total_value += price

print("Total Value:", round(total_value, 2))

for item, price in price_list.items():
  price_list[f"{item}"] = round(price * 0.9, 2)

total_discount = 0

for product, price in price_list.items():
  print(f"{product}: {price}")
  total_discount += price

print("Total Value:", round(total_discount, 2))