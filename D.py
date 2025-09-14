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

N, K = mul()
# group i has C people
# they join at the end of queue at time A
# leave the restaurant at B

# conditions
# group is in front of queue
# K or fewer people in restaurant

A,B,C = [],[],[]
for _ in range(N):
    a,b,c = mul()
    A.append(a) #jointime
    B.append(b) #leavetime aftter joining
    C.append(c) #count

currenttotal = 0
currenttime = 0


tracker = {}
for i in range(N):
    if currenttotal + C[i] <= K:
        #print("adding", C[i], "at time", A[i])
        currenttime += max(A[i]-currenttime, 0)
        currenttotal += C[i]
        print(currenttime)
        tracker[i] = {"count":C[i], "leavetime":B[i]+currenttime}
        #print(tracker)
    else:
        while currenttotal + C[i] > K:
            x = min(tracker, key=lambda k: tracker[k]['leavetime'])
            currenttotal -= tracker[x]["count"]
            currenttime = tracker[x]["leavetime"]
            #print("removing", tracker[x], "at time", currenttime)
            del tracker[x]
        currenttotal += C[i]
        tracker[i] = {"count":C[i], "leavetime":B[i]+currenttime}
        print(currenttime)