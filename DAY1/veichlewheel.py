a=int(input("enter"))
w=int(input("enter"))
for i in range(0,a+1):
    for j in range(0,a+1):
        if i+j==a and ((4*i)+(2*j)==w):
            print(i,j)
        