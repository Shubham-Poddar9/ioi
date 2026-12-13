def value(n):
    arr=[1]*n+[n]+[1]*n
    size=len(arr)
    for i in range(size):
        left=0
        right=0
        for j in range(i):
            left+=arr[j]
        for k in range(i+1,size):
            right+=arr[k]
        if left==right:
            return arr[i]

    return -1

n=int(input("enter a number"))

print(value(n))