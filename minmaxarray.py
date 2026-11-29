def minimun(a,size):
    temp=a[0]
    for i in range(1,size):
        temp=min(temp,a[i])
    return temp

def maximun(a,size):
    temp=a[0]
    for i in range(1,size):
        temp=max(temp,a[i])
    return temp

a=[23,787,1,2323,34534543,9]
size=len(a)
print(minimun(a,size))
print(maximun(a,size))
print(size)