proid=input("enter").split()
count={}
for i in proid:
    if i in count:
        count[i]+=1
    else:
        count[i]=1
lost=set()
for i in count:
    if count[i]==1:
        lost.add(i)
        
print(lost)