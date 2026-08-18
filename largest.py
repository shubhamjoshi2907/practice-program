a=int(input("enter the number"))
b=int(input("enter the number "))
c=int(input("enter the number"))
if a>b and a>c:
    largest=a
elif b>a and b>c:
    largest=b
else:
    largest=c
print("the largest number is ",largest)    

