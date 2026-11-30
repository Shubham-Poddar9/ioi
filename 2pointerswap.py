def reverse(n):
    arr,i,j=list(range(1,n+1)),0,n-1
    while i<j:
        arr[i],arr[j]=arr[j],arr[i]
        i+=1;j-=1
    return arr

print(reverse(4))
print(reverse(6))
n=int(input("enter the size of list : "))
print("reverse of the number",reverse(n))