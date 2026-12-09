salary = float(input())
experience = int(input())

if experience > 10:
    bonus = salary * 0.20
elif 6 <= experience <= 10:
    bonus = salary * 0.15
elif 3 <= experience <= 5:
    bonus = salary * 0.10
else:
    bonus = salary * 0.05

final_salary = salary + bonus

print("Bonus: Rs.", bonus)
print("Final Salary: Rs.", final_salary)