def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b
def lcm(a, b):
    greater = max(a, b)
def main():
    
    
    while True:
        
        print("1.Add  2.Sub  3.Mul  4.Div 5.lcm  0.Exit")
        choice = input("Enter choice = ")
        
        if choice == '0':
            print("closed")
            break
            
        if choice in ['1','2','3','4']:
            try:
                a = float(input("first num: "))
                b = float(input("second num: "))
            except:
                print(" enter valid numbers!")
                continue
            
            if choice == '1':
                print(f"Result: {a} + {b} = {add(a, b)}")
            elif choice == '2':
                print(f"Result: {a} - {b} = {sub(a, b)}")
            elif choice == '3':
                print(f"Result: {a} × {b} = {mul(a, b)}")
            elif choice == '4':
                print(f"Result: {a} ÷ {b} = {div(a, b)}")
            elif choice == '5':
                print(f"Result: {a} + {b} = {lcm(a, b)}")




        else:
            print(" Pick 0 to 4")

main()
