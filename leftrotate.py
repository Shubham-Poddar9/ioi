def left(n):
    arr=[1,2,3,4,5,6]
    n=n%len(arr)
    return arr[n:]+ arr[:n]

print(left(2))
print(left(3))

n=int(input("enter the no of rotation "))

print("left rotate is done = ",left(n))