import operator
i = int(0)

ops = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
    '**': operator.pow,
    '//': operator.floordiv,
    '%': operator.mod
}

a = float(input("Please Enter A Numeric Value: "))
b = float(input("Please Enter A Different Numeric Value: "))
op = str(input("Please Enter Arithmetic Operator: "))


if op in ops:
    print(ops[op](a, b))