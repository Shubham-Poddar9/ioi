def zeros(n):
    arr=[1]+[0]*n +[1]
    streak=best=0
    for x in arr:
        if not x: streak+=1
        else: streak=0
        if streak>best:best=streak
    return best

print(zeros(2))
print(zeros(4))

n=int(input("enter any no"))

print(zeros(n))