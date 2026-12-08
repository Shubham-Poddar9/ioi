def ones(n):
    arr=[1]*n+[0]+[1]*n
    streak=best=0
    for x in arr:
        if x:streak +=1
        else: streak=0
        if streak>best:best=streak
    return best

print(ones(3))
print(ones(4))

n=int(input("enter a any no"))

print(ones(n))