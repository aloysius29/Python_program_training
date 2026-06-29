n=list(map(int,input("enetr").split()))
ev=0
od=0
for i in n:
    if i%2==0:
        ev+=1
    else:
        od+=1
print(ev)
print(od)
        
