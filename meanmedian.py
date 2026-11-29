a=[10,30,20,50,40]
total=sum(a)
n=len(a)
mean=total/n
print("mean is = ",mean)

a.sort()
if n%2==0:
    median=(a[n//2-1]+a[n//2])/2
else:
    median=a[n//2]
print("meadian is = ", median)