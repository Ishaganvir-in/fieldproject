''' Write a program to input marks and display grade according to the follwing rules : Marks>=90 :A
marks>=80 : B, mark>=70: C, marks>=D else fail.'''
# Program to display grade based on marks

marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
else:
    print("Fail")
