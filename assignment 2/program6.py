age = int(input())
ticket_price = float(input())

if age < 12:
    discount = ticket_price * 0.50
elif age <= 25:
    discount = ticket_price * 0.20
elif age <= 59:
    discount = 0.0
else:
    discount = ticket_price * 0.30

final_price = ticket_price - discount

print(f"Discount: Rs. {discount}")
print(f"Final Ticket Price: Rs. {final_price}")