
n=str(input("enter the letter"))
n=n.lower()
n=n.replace(" ","")
org=n
rev = n[::-1]
if org ==rev:
    print("yes")
else:
    print("not")
