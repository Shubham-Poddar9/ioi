class Data:
    def __init__(self,value,index,count=0):
        self.value=value
        self.index=index
        self.count=count
def index1(arr):
    if arr is None or len(arr)<2:
        return
    he={}

    for i in range(len(arr)):
        he.setdefault(arr[i],Data(arr[i],i)).count +=1

    values=[*he.values()]

    values.sort(key=lambda x:(-x.count,x.index))
    k=0
    for data in values:
        for j in range(data.count):
            arr[k]=data.value
            k+=1

arr=[2,4,4,4,2,4,6,8,1,7,8]
print(arr)
index1(arr)
print(arr)