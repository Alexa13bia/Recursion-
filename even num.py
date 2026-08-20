#print even number using recursion
def fun(i,n):
    if n>i:
        fun(i,n-1)
    if n%2==0:
     print(n)    
 
fun(1,100)   
        