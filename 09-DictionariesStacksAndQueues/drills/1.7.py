shop = {
'Laptop': 15,
'Desktop PC': 10,
'Monitor': 25,
'Keyboard': 50,
'Mouse': 60,
'External Hard Drive': 30,
'Printer': 12,
'Router': 20,
'USB Flash Drive': 100,
'Graphics Card': 8
}

total_quantity = 0
for product, quantity in shop.items():
  print(f"{product}: {quantity}")
  total_quantity += quantity

print(total_quantity)