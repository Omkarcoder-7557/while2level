#WRITE A PYTHON PROGRAM WHICH WILL CALCULATE THE FACTORIAL OF A NUMBER (WITH REVERSE LOGIC)
n=int(input("enter a number:"))
if(n<0):
    print("enter a positive number")
else:
    s=1
    i=n #for storing the initial value of n
    while(n>0):
        s=s*n
        n-=1
    else:
        print("factorial {}!={}".format(i,s))