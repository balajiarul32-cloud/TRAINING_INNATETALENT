price1 = float(input("Enter first product price: "))
price2 = float(input("Enter second product price: "))

total = price1 + price2

if price1 > price2:
    higher = price1
    lower = price2
else:
    higher = price2
    lower = price1

print("Total Bill:", total)
print("Higher Price:", higher)
print("Lower Price:", lower)
