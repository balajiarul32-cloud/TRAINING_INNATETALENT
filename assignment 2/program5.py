# Get purchase amount
amount = float(input())

# Calculate discount
if amount > 10000:
    discount = amount * 0.20
elif amount >= 5000:
    discount = amount * 0.10
elif amount >= 2000:
    discount = amount * 0.05
else:
    discount = 0

# Calculate final bill
final_bill = amount - discount

# Display output
print("Discount Amount: {:.2f}".format(discount))
print("Final Bill: {:.2f}".format(final_bill))