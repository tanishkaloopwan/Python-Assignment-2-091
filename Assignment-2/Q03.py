a,b=map(int,input("Enter dividend and divisor: ").split())
if b: print("Remainder:",a-(a//b)*b)
else: print("Division by zero is not allowed")
