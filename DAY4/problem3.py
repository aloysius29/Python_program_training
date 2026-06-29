products=eval(input("enetr"))
choice=input("key or value")
if choice=="key":
    sorteddic=dict(sorted(products.items()))
    print("sorted dictionary",sorteddic)
elif choice=="price":
    sorteddic=dict(sorted(products.items(),key=get_value))
    print(sorteddic)
else:
    print("onvalid")
    
    