# write python program to do arithmetic calculations 
n1=int(input("enter n1 :"))
n2=int(input("enter n1 :"))
print(f"n1 + n2 = {n1+n2 }")
print(f"n1 - n2 = {n1-n2 }")
print(f"n1 * n2 = {n1*n2 }")
res=(n1//n2)
print(f"n1 / n2 = {res }") # floor division 5
if n2 ==0:
    print("division by zero not supported")
else:
    res=(n1/n2)
    print(f"n1 / n2 = {res }") # division
