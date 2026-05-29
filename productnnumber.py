#WRITE A PYTHON PROGRAM WHICH WILL CALCULATE THE FACTORIAL OF A NUMBER
n=int(input("enter a number"))
if (n<=0):
    print("enter a positive number")
else:
    i=1
    s=1
    while(i<=n):
        s=s*i
        i+=1
    else:
        print("the multiplication of first {} no is {}".format(n,s))
print("*"*50)