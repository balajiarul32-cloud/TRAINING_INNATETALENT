deposit_amount = float(input())

if deposit_amount > 500000:
    rate = 8
elif deposit_amount >= 200000:
    rate = 6
elif deposit_amount >= 50000:
    rate = 4
else:
    rate = 2

annual_interest = deposit_amount * rate / 100
maturity_amount = deposit_amount + annual_interest

print(f"Annual Interest: Rs. {annual_interest:.2f}")
print(f"Maturity Amount: Rs. {maturity_amount:.2f}")