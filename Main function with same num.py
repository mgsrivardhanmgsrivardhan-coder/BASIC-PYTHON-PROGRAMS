# All arithmetic operations in one program

def add(a, b):
    total = a + b
    print(f"Sum of {a} + {b} = {total}")
    return total

def subtract(a, b):
    diff = a - b
    print(f"Difference of {a} - {b} = {diff}")
    return diff

def multiply(a, b):
    product = a * b
    print(f"Product of {a} x {b} = {product}")
    return product

def division(a, b):
    if b == 0:
        print("Division: Cannot divide by zero")
        return None
    result = a / b
    print(f"Division of {a} / {b} = {result}")
    return result

def hcf(a, b):
    hcf_val = 1
    for i in range(2, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            hcf_val = i
    print(f"HCF of {a} and {b} = {hcf_val}")
    return hcf_val

def lcm(a, b):
    hcf_val = hcf(a, b)  # reuse hcf function
    lcm_val = (a * b) // hcf_val
    print(f"LCM of {a} and {b} = {lcm_val}")
    return lcm_val



def main():
    # Taking dynamic input once
    x = int(input("Enter first number: "))
    y = int(input("Enter second number: "))
    
    print("\n--- Results ---")
    add(x, y)
    subtract(x, y)
    multiply(x, y)
    division(x, y)
    hcf(x, y)
    lcm(x, y)
    

# Call main to run everything
main()
