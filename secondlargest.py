def secondlargest(a,size):
    largest=secondlargest=-23456789451
    for i in range(size):
        if(a[i]>largest):

            secondlargest=largest
            largest=a[i]

        elif(a[i]>secondlargest and a[i] != largest):
            secondlargest=a[i]

    print(secondlargest)

a=[1,2,3,4,5,6,7,8,9]
size=len(a)
secondlargest(a,size)