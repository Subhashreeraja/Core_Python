#1.square or not
length=int(input("Enter the length:"))
width=int(input("Enter the width:"))
if length==width:
    print("square")
else:
    print("not a square")


#2. even or odd
num=int(input("Enter the number:"))
if num%2==0:
    print("even")
else:
    print("odd")



#3. positive negative or zero
num=int(input("Enter the number:"))
if num>0:
    print("positive")
elif num==0:
    print("zero")
else:
    print("negative")



#4. eligible or not
age=int(input("Enter the number:"))
if age>=4:
    print("eligible")
else:
    print("not eligible")



#5. under budget or not
amount=int(input("Enter the amount:"))
if amount<=15000:
    print("Mobile chosen is within the budget")
else:
    print("Mobile chosen is beyond the budget")