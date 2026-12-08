monthly_expenses = [
   [200, 50, 100],  # Week 1
   [180, 60, 110],  # Week 2
   [220, 55, 105],  # Week 3
   [210, 65, 95]    # Week 4
]

# Calculates expenses
# Use loop statements
total = 0
food = 0
transport = 0
utilities = 0
week_1 = sum(monthly_expenses[0])
week_2 = sum(monthly_expenses[1])
week_3 = sum(monthly_expenses[2])
week_4 = sum(monthly_expenses[3])

for row in monthly_expenses:
  for cell in row:
    total += cell
  food += row[0]
  transport += row[1]
  utilities += row[2]

# Print expenses
print('MONTHLY EXPENSES')
print('----------------')
print('Food:', food)
print('Transport:', transport)
print('Utilities:', utilities)
print('Week 1:', week_1)
print('Week 2:', week_2)
print('Week 3:', week_3)
print('Week 4:', week_4)
print('---------------')
print('TOTAL:', total)
