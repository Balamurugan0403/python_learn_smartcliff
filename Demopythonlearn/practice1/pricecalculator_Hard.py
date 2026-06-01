total = 0
item = 1
while True:
    price = int(input(f"Enter the price of the {item} item: "))
    quantity = int(input(f"Enter the quantity of the {item} item: "))
    total = total + (price * quantity)
    choice = input("Do you want to enter another item? (yes/no): ")
    if choice.lower() == "no":
        break
    item = item + 1
print("Total Price:", total)