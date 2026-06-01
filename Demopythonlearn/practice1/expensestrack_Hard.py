income=float(input("Enter your monthly income:"))
expenses=input("Enter your expenses (space separated):")
expenses=expenses.split() #split the string and convert to list
total_expense=0
for expense in expenses:
    total_expense=total_expense+float(expense.strip()) #for removing whitepsaces and converting to float
print(f"Remaining budget:\n ${income-total_expense:.2f}")
