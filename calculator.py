#!/usr/bin/env python3
import math

def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b
def mod(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot modulo by zero")
    return a % b
def power(a, b): return a ** b
def sqrt(a):
    if a < 0:
        raise ValueError("Cannot take square root of a negative number")
    return math.sqrt(a)

def get_number(prompt):
    while True:
        s = input(prompt).strip()
        try:
            return float(s)
        except ValueError:
            print("Please enter a valid number.")

def main():
    print("Simple Calculator — Python")
    menu = """\nChoose operation:
1) Add
2) Subtract
3) Multiply
4) Divide
5) Modulus
6) Power (a^b)
7) Square root (√a)
0) Exit
"""
    while True:
        print(menu)
        choice = input("Enter choice: ").strip()
        if choice == '0':
            print("Goodbye!")
            break
        try:
            if choice in ('1','2','3','4','5','6'):
                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")
                if choice == '1':
                    res = add(a,b)
                elif choice == '2':
                    res = sub(a,b)
                elif choice == '3':
                    res = mul(a,b)
                elif choice == '4':
                    res = div(a,b)
                elif choice == '5':
                    res = mod(a,b)
                else:
                    res = power(a,b)
                print("Result:", res)
            elif choice == '7':
                a = get_number("Enter number: ")
                print("Result:", sqrt(a))
            else:
                print("Invalid choice — try again.")
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
