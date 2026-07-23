# All operations with separate inputs for each function

def add():
    a = float(input("ADD → Enter first number: "))
    b = float(input("ADD → Enter second number: "))
    total = a + b
    print(f"Sum = {total}\n")
    return total

def subtract():
    a = float(input("SUB → Enter first number: "))
    b = float(input("SUB → Enter second number: "))
    diff = a - b
    print(f"Difference = {diff}\n")
    return diff

def multiply():
    a = float(input("MUL → Enter first number: "))
    b = float(input("MUL → Enter second number: "))
    product = a * b
    print(f"Product = {product}\n")
    return product

def division():
    a = float(input("DIV → Enter numerator: "))
    b = float(input("DIV → Enter denominator: "))
    if b == 0:
        print("Division: Cannot divide by zero\n")
        return None
    result = a / b
    print(f"Division = {result}\n")
    return result

def hcf():
    a = int(input("HCF → Enter first number: "))
    b = int(input("HCF → Enter second number: "))
    hcf_val = 1
    for i in range(2, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            hcf_val = i
    print(f"HCF = {hcf_val}\n")
    return hcf_val

def lcm():
    a = int(input("LCM → Enter first number: "))
    b = int(input("LCM → Enter second number: "))
    # find HCF first
    hcf_val = 1
    for i in range(2, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            hcf_val = i
    lcm_val = (a * b) // hcf_val
    print(f"LCM = {lcm_val}\n")
    return lcm_val



def main():
    print("--- Arithmetic Operations Calculator ---\n")
    add()
    subtract()
    multiply()
    division()
    hcf()
    lcm()
    
    print("--- All operations completed ---")

# Run the program
main()
