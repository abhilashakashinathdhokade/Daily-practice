# Pass or Fail Checker
marks = [72, 64, 81, 55, 90]
average = sum(marks) / len(marks)

print("Average marks:", round(average, 1))

if average >= 40:
    print("Status: Pass")
else:
    print("Status: Fail")