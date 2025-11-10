# Write a program to display the sum of all even number between 1 to 50 using loop
sum =0 
for num in range (1,51):
    if num % 2 ==0:
        sum += num
print("The number of all even numbers is : ", sum)        