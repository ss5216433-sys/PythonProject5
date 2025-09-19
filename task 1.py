x=int(input("enter a number- "))
def fact(x):
    if x<2:
        return 1
    else:
        return x*(fact(x-1))
result=fact(x)
print(('factorial of ')+ str(x) + (' is- '),result)