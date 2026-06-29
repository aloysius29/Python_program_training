n=int(input("enter"))
square = n*n
digits=len(str(n))
right=square%(10**digits)
left=square//(10**digits)
if left+right==n:
    print("yes")
else:
    print("no")