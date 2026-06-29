n=int(input("eneter"))
def no(n):
    if n>100:
        return n-10
    else:
        return no(no(n+11))
print(no(n))