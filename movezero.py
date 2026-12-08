def move(n):
    arr=[0,1]*n
    write=0
    for x in arr:
        if x: arr[write]=x; write+=1
    arr[write:]=[0]*(len(arr)-write)
    return arr

print(move(3))
print(move(4))

n=int(input("enter a no "))

print(move(n))