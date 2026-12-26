def navie(a,b,c):
    for i in range(b):
        for j in range(b):
            if (i==j):
                continue

            if (a[i]+a[j]==c):
                return (a[i],a[j])

            if(a[i]+a[j]>c):
                break

    return 0
arr=[1,3,5,6,12,19]
d=len(arr)
e=25

print(navie(arr,d,e))