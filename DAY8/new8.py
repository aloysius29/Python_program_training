str="226"
n=len(str)
dp=[0]*(n+1)
dp[0]=1
dp[1]=1
for i in range(2,n+1):
    od=int(str[i-1:i])
    if 1<=od<=9:
        dp[i]=dp[i]+dp[i-1]
    td=int(str[i-2:i])
    if 10<=td<=26:
        dp[i]=dp[i]+dp[i-2]
print(dp[n])