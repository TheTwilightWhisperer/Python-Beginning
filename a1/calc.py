import operator
import math

ops = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
    '//': operator.floordiv,
    '**': operator.pow,
    '%': operator.mod,
}
trig = {
    'sin': math.sin,
    'sinh': math.sinh,
    'cos': math.cos,
    'cosh': math.cosh,
    'tan': math.tan,
    'tanh': math.tanh
}

op = str(input("Please Enter the Operator: "))

if op in trig:
    while True:
        a = input("Please Enter The Angle Radians: ")
        try:
            a = float(a)
            break
        except ValueError:
            print("Invalid Input. Please Enter a number!")
    print(trig[op](a))

if op in ops:
    while True:
        a = input("Please Enter The First Number: ")
        b = input("Please Enter The Second Number: ")
        try:
            a = float(a)
            b = float(b)
            break
        except ValueError:
            print("Invalid Input. Please Enter a number!")
    print(ops[op](a, b))
    