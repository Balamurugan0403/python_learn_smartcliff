quantities = input("Enter quantities of products (comma-separated): ")
prices = input("Enter prices of products (comma-separated): ")

q = quantities.split(",")
p = prices.split(",")

total = 0

for i in range(len(q)):

    total = total + (float(q[i]) * float(p[i]))

print("Total value of the inventory:", total)