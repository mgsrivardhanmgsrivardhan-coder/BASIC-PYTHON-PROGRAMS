# Program to find LCM of two numbers

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

# Step 1: Find HCF first
HCF = 1
for i in range(2, min(a, b) + 1):
    if a % i == 0 and b % i == 0:
        HCF = i

# Step 2: Use formula LCM = (a * b) // HCF
LCM = (a * b) // HCF

print("First Number is:", a)
print("Second Number is:", b)
print("LCM of the numbers is:", LCM)
