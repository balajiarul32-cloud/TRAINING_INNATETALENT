m1 = int(input())
m2 = int(input())
m3 = int(input())
m4 = int(input())
m5 = int(input())

total = m1 + m2 + m3 + m4 + m5
average = total / 5

if average >= 90:
  grade = "A"
elif average >= 80:
  grade = "B"
elif average >= 70:
  grade = "C"
elif average >= 60:
  grade = "D"
elif average >= 50:
  grade = "E"
else:
  grade = "Fail"

print("Total Marks:", total)
print("Average Marks: {:.2f}".format(average))
print("Grade:", grade)