# Write a program to reverse a given number using a loop

# Input from the user
num = int(input("Enter a number: "))
reverse = 0

while num > 0:
    digit = num % 10          # Get the last digit
    reverse = (reverse * 10) + digit
    num = num // 10           # Remove the last digit

print("Reversed number:", reverse)