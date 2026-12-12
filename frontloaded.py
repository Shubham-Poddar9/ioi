def front(n):
    arr=[1]*n+[-1]
    current=best=arr[0]
    for x in arr[1:]:
        if current<0:current=x
        else:current=current+x
        if current>best:best=current

    return best

print(front(2))
print(front(4))

n=int(input("enter the no"))
print(front(n))