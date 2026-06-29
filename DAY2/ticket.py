nticket=int(input("enter"))
category=int(input("if student enter 1 if not enter 0"))
if category ==1 and nticket<15:
    sp=200*nticket
    spp=(0.05*sp)
    sppp=sp-spp
    print(sppp,"student discount")
elif category==1 and nticket>=15:
    sp=200*nticket
    spp=(0.05*sp)
    sp1=sp*0.2
    sppp=sp-spp-sp1
    print(sppp,"max discount")
elif category==0 and nticket<15:
    sp=200*nticket
    print(sp,"no discount")
elif category==0 and nticket>=15:
    sp=200*nticket
    spp=0.2*sp
    sppp=sp-spp
    print(sppp,"max discount")