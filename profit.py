def profit(n):
    prices=[1,n,1,n,1]
    profit=0
    for i in range(1,len(prices)):
        if prices[i]>prices[i-1]:
            profit+= prices[i]-prices[i-1]
    return profit

print(profit(4))
print(profit(5))

n=int(input("enter other no "))

print(profit(n))