"""You are given a string S of Size N , you have to perform a particular type of query multiple times on this string, the query is
,for any string T, find the length of a lexicographically smallest suffix string of S start with T, if theres no suffix return 0 .
After performing the queries you have to return the sum of all queries, Since the answer can be very large return it in modulo 10^9+7
IP 13 
1
mzadpoghyykht
yk
OP:
4
I/p:
12
2
ktmrgjswhwxu
Z 
w
OP:5  

"""
ans=0
s=input()
p=input()
q=(p.split())
for i in q:
    k=s.find(i)
    if k==-1:
        ans+=0
    else:
        ans+=len(s[k:])
print(ans)
