def smallest(num,left=None,right=None):
    if left is None and right is None:
        (left,right)=(0,len(num)-1)

    if left>right:
        return left

    mid=left+(right-left)//2

    if num[mid]==mid:
        return smallest(num,mid+1,right)

    else:
        return smallest(num,left,mid-1)

num=[0,1,2,6,9,11,15]
print(smallest(num))