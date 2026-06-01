string=input("Enter a list of product names separated by commas: ");
product_list=string.split(",") #split the string and convert to list
print("List of Products: ")
for product in product_list:
    print(product.strip()) #for removing whitepsaces