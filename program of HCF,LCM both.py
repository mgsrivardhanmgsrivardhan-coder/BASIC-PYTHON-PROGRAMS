
# Program to find HCF and LCM of two numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

HCF = 1

for i in range(2, a + 1):
    if a % i == 0 and b % i == 0:
        HCF = i

print("First Number = ", a)
print("Second Number = ", b)
print("HCF of the numbers is:", HCF)

LCM = (a * b) // HCF
print("LCM of the two numbers is:", LCM)
