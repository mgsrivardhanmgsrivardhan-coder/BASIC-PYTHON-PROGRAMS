# the addition program
# input from the user 
num1 = float(input("Enter first number  : "))
num2 = float(input("Enter second number : "))
# Add the numbers 
total = num1 + num2
#  the result
print("The total sum of both numbers :", total)



# the substraction program 
#  input from  user
num1 = float(input("Enter first number : "))
num2 = float(input("Enter second number: "))
#  subtraction
difference = num1 - num2
#  result
print(f"the total Difference of both numbers : {difference}")




# the multiplication program 
# Get integer input from the user
num = int(input("Enter the number for multiplication = "))

print(f"table number :")
# Loop 10 times from 1 to 10
for i in range(1, 11):
    product = num * i
    print(f"{num} x {i} = {product}")
