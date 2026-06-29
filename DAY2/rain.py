n=int(input("enter rain heaviness"))
if n<=1:
    print("no rain")
elif n>1 and n<=5:
    print("light")
elif n>5 and n<=10:
    print("moderate")
else:
    print("heavy")