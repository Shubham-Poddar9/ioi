def big(n):
    arr=[-n]+[1]*n
    current=best=arr[0]
    for x in arr[1:]:
        if current<0: current=x
        else:current=current+x
        if current>best:best=current
    return best

print(big(2))
print(big(3))
n=int(input("enter the no "))
print(big(n))