# headline
# types of operator
1.arithmetic operator
 +,-,*,**,%,/,//
2.assignment
 ==,!=,-=,+=,//=,/=,**=
3.logical operator
 and or not
4.relational
 ==,<=,>=
5.bitwise
 &,|,~,<<,>>
6.membership
 in, not in
7.identity 
 is
8.ternary

# swap two variables
a=10
b=15
a=a^b
b=a^b
a=a^b
print(a,b)

# electricity bill calculator
first 100 units = 1.50/unit
next 100 units = 2.50 units
above 200 units = 4 units
calculate bill
n=int(input("enter"))
if(n<=100 and n>0):
    result=n*1.5
elif(n<=200):
    result=((100*1.5)+((n-100)*2.5))
else:
    result=((100*1.5)+(100*2.5)+((n-200)*4))
print(result)

# keprekr number
n=int(input("enter"))
square = n*n
digits=len(str(n))
right=square%(10**digits)
left=square//(10**digits)
if left+right==n:
    print("yes")
else:
    print("no")

# 