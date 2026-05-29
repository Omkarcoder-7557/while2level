#WRITE A PYTHON PROGRAM WHICH WILL PRINT THE NUMBER AND SQURES AND CUBES AND THERE SUM
import sys
n=int(input("enter the number:"))
if(n<0):
    print("please enter a positive number")
    sys.exit()
print("*"*50)
print("number\t\tsqure\t\tcube")
print("*"*50)
i=0
s=0
ss=0
cs=0
while(i<=n):
    s=s+i
    ss=ss+i*i
    cs=cs+i*i*i
    print("{}\t\t\t{}\t\t\t\t{}".format(i,i*i,i*i*i))
    i=i+1
else:
    print("*"*50)
    print("the no sum={}".format(s))
    print("the squre sum={}".format(ss))
    print("the cube sum={}".format(cs))