n=int(input("enter"))
if(n<=100 and n>0):
    result=n*1.5
elif(n<=200):
    result=((100*1.5)+((n-100)*2.5))
else:
    result=((100*1.5)+(100*2.5)+((n-200)*4))
print(result)
    
    