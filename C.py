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

N, R = mul()
L = seq()

ptr = R
# room 0, door1, room 1, door2, ..., room N-1, door N, room N
#visit first unlocked door
while not all (x == 1 for x in L):
    for i,x in enumerate(L):
        if x == 0:
            print("leftmost unlocked door is in room", i)
            tovisit = i + 1
            break
    dir = 1 if ptr < tovisit else -1
    while ptr != tovisit:
        ptr += dir
        if L[ptr] == 1:
            print("moved to room", ptr, "but door is locked")
            # unlock
            L[ptr] = 0
            print("unlocked door in room", ptr)
        else:
            print("moved to room", ptr)
    break