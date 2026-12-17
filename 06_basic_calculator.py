# Error: forgot quotes around the prompt text which gave me (SyntaxError)
# a=int(input(first no.: ))
# b=int(input(second no.: ))

# Fixed:
a = int(input("first no.: "))
b = int(input("second no.: "))

print("sum: ", (a+b))
print("diff: ", (a-b))
print("product: ", (a*b))

# one more error: if we divide by zero it'll give us ZeroDivisionError, so we do this
# print("divide: ", (a / b))
if b != 0:
    print("divide: ", (a/b))
else:
    print("divide: cannot be divided by zero")