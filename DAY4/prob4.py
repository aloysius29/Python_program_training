prices=[7,1,5,3,6,4]              
cs=0
ms=0
for i in range(1,len(prices)):
    diff=prices[i]-prices[i-1]
    cs=max(0,cs+diff)
    ms=max(ms,cs)
print(ms)
        
            