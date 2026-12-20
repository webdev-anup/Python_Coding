#  python function to check palindrome number

def is_palindrome(num):
    return str(num) == str(num)[::-1]

n = int(input("Enter a Number: "))
if is_palindrome(n):
    print(n, "is a palindrome.")
else:
    print(n, "is not a palindrome.")
