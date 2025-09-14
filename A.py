import sys
import math
from sys import stdin,stdout
from math import gcd,floor,sqrt,log

sys.setrecursionlimit(100000000)

inp    =lambda:int(input())
strng  =lambda:input().strip()
jn     =lambda x,l: x.join(map(str,l))
strl   =lambda:list(input().strip())
mul    =lambda:map(int,input().strip().split())
mulf   =lambda:map(float,input().strip().split())
seq    =lambda:list(map(int,input().strip().split()))

ceil   =lambda x:int(x) if(x==int(x)) else int(x)+1
cdiv   =lambda x,d: x//d if(x%d==0) else x//d+1

fl  =lambda:stdout.flush()
sts =lambda:stdin.readline()
sti =lambda:int(stdin.readline())
pr  =lambda x:stdout.write(str(x))

mod=1000000007

X,C=mul()
withdraw = (X // 1000) * 1000  # Start with the largest multiple of 1000 <= X

while withdraw > 0:
    tax = C * (withdraw // 1000)
    if tax + withdraw <= X:
        break
    withdraw -= 1000

if withdraw < 1000:
    withdraw = 0

print(withdraw)