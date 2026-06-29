num=int(input("enetr"))
i=0
sum=num
if num==0:
    print("false")
else:
    while num > 0:
        num = num // 10
        i += 1
for s in range(i) :
    a=sum%10
    b=sum//10
    sum=a+b
print (sum)