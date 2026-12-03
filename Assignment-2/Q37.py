n=abs(int(input("Enter integer: ")))
count=0
while n: count+=1; n//=10
print("Digits:",count if count else 1)
