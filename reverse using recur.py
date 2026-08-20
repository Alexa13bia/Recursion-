num =[4,7,6,8,9,1,5]
l=0
r=num(len)-1

def reverse(num,l,r):
    if l>=r:
        num[l],num[r]=num[l],num[l]