#WRITE A PYTHON PROGRAM WHICH WILL PRINT THE STRING IN ALL DIRECTION BY USING WHILE LOOP
s="python"
print("first logic")
i=0
while(i<len(s)):
    print(s[i])
    i=i+1
print("second logic")
i=len(s)-1
while(i>=0):
    print(s[i])
    i=i-1
print("third logic")
i=-len(s)
while(i<=-1):
    print(s[i])
    i+=1
print("fourth logic")
i=-1
while(i>=-len(s)):
    print(s[i])
    i=i-1
print("*"*50)