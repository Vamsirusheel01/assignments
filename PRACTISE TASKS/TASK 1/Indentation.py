#question 1 - Write a program which prints "Adults" if age is greater than 18

age = int(input("Enter your age: "))  
if age > 18:
    print("Adults")
else:
    print("Underage")


#question 2 -Create a for loop that prints numbers 1 to 5.

for i in range(1, 6):
    print(i)

#question 3 - Fix an incorrectly indented program. 

n = 3
if n > 0:
    print("Positive number") #here the print statement is correctly indented to be inside the if block

    