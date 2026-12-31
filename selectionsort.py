a=[64,25,12,22,11]
for i in range(len(a)):
    id=i
    for j in range(i+1,len(a)):
        if a[id]>a[j]:
            id=j
    a[i],a[id]=a[id],a[i]

print(a)