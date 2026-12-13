def index1(n):
    arr=[1]*n+[0]+[1]*n
    size=len(arr)
    for i in range(size):
        left=0
        right=0
        for j in range(i):
            left+=arr[j]
        for k in range(i+1,size):
            right+=arr[k]
        if left==right:
            return i

    return -1

n=int(input(" enter a number "))
print(index1(n))