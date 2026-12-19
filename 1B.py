# program to determine grade based on SGPI
# IF-ELIF Statements

SGPI = float(input("Enter Your SGPI: "))
if 9.00 <= SGPI <= 10.00:
    grade = 'O'
elif 8.00 <= SGPI <= 8.99:
    grade = 'A+'
elif 7.00 <= SGPI <= 7.99:
    grade = 'B+'
elif 6.00 <= SGPI <= 6.99:
    grade = 'B'
else:
    grade = 'Fail'
print("Your grade is: " + grade)
