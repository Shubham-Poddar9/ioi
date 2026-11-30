def group(n):
    arr=[12,4357,55555,2434,1111,334]
    for i in range(0,6,n):
        arr[i:i+n]=arr[i:i+n][::-1]
    return arr

print(group(2))
print(group(4))

n=int(input("enter the group size : "))

print("this is group reverse ",group(n))