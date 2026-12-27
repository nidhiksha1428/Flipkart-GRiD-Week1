
# Flipkart GRiD - Week 1 Exercises

product = "Laptop"
price = 45000
quantity = 2
available = True

print("Product:", product)
print("Price:", price)
print("Quantity:", quantity)
print("Available:", available)


customer = input("Enter customer name: ")
print("Welcome", customer)


amount = 1500

if amount >= 1000:
    print("Eligible for sample discount")
else:
    print("No sample discount")


for i in range(1, 6):
    print("Order number:", i)


price = 500
quantity = 3
total = price * quantity

print("Total price:", total)
