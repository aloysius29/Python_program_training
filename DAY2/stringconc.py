name=input("enetr name ")
mid=len(name)//2
name1=name[:mid]
name2=name[mid:]
revname1=name1[::-1]
revname2=name2[::-1]
result=revname1+revname2
print(result)
    