numm=list(map(int,input("enetr").split()))
k=int(input("enter"))
fre=dict()
for num in numm:
    fre[num]=fre.get(num,0)+1
for num,count in fre.items():
    if count>k:
        print(f"{num}:{count}times")
    