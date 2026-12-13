def sum1(n):
    arr=[0]*n+[1]*n
    size=len(arr)
    for i in range(size- n +1):
        current=0
        for j in range(i,i+n):
            current+=arr[j]
        if current==n:
            return i

    return -1

n = int(input("enter a number"))
print(sum1(n))