import math
def Checker(n):
    if n%2==0:
        Even_odd="Even"
    else:
        Even_odd="Odd"
    if n<=1:
        prime="Not Prime"
    else:
        prime="Prime"
        for i in range(2,int(math.sqrt(n))+1):
            if n%i == 0:
                prime="Not Prime"
                break
    print(f"{Even_odd} and it is {prime}")
n=int(input("Enter the Number: "))
Checker(n)