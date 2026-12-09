total_working_days = int(input())
present_days = int(input())

attendance_percentage = (present_days / total_working_days) * 100

print(f"Attendance Percentage: {attendance_percentage:.2f}%")

if attendance_percentage >= 95:
    print("Excellent Attendance")
elif attendance_percentage >= 85:
    print("Good Attendance")
elif attendance_percentage >= 75:
    print("Eligible for Examination")
else:
    print("Not Eligible")