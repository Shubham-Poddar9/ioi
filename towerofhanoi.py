def hanoi(n):
    if n==0:
        return 0
    return 2*hanoi(n-1)+1

print("hanoi(1)= ",hanoi(1))
print("hanoi(2)=",hanoi(2))

n=int(input("Enter no of disks(try3or4): "))
guess=input("what is your guess")
print(hanoi(n),"your guess",guess)