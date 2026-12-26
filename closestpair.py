max_val=10000000

def closest(a,b,c):
    res_l,res_r=0,0
    l,r,diff=0,b-1,max_val
    while r>l:
        if abs(a[l]+a[r]-c)<diff:
            res_l=l
            res_r=r
            diff=abs(a[l]+a[r]-c)

        if a[l]+a[r]>c:
            r-=1
        else:
            l+=1

    print("closest pair is ",a[res_l],a[res_r])
arr=[2,3,5,7,8]
d=len(arr)
e=18
closest(arr,d,e)