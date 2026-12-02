def rain(n):
    bars=[0,n,0,n,0]
    return min(max(bars[:3]),max(bars[2:]))-bars[2]

print(rain(9))
print(rain(7))

n=int(input("enter the no "))
print(rain(n))