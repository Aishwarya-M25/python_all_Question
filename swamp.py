#write a program to swamp two numbers by using 3 rd variable 
a=int(input("enter a value"))
b=int(input("enter b value"))
print(f" originalvalue of a: {a} ,b: {b}")
temp=a
a=b
b=temp
print(f"after swamp a:{a} , b:{ b}")

