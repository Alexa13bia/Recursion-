n=int(input("enter then value : "))
def fun(n):
    if n==1:
        return 1
    
    return n +fun(n-1)

result=fun(n)
print(result)
