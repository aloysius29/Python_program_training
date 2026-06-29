a=int(input("enter"))
b=int(input("enter"))
c=int(input("enter"))
d=int(input("enter"))
if a>b and a>c and a>d:
    print(a,"is grester")
elif b>a and b>c and b>d:
    print(b,"is grester")
elif c>a and c>b and c>d:
    print(c,"is grester")
else:
    print(d,"is greater")