categories = ["Food", "Transport", "Rent","Entertainment"]
expenses = [500, 150, 1000, 200]

max_expense = max(expenses)
biggest_expense = expenses.index(max_expense)
print("Most expensive expense this month was:", f"{categories[biggest_expense]}:", max_expense)