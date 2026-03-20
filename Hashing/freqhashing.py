string="programming"
from collections import Counter
count=dict(Counter(string))
print(count)
order={}
for i in range (len(string)):
    if string[i] not in order:
        order[string[i]]=i
print(order)
sortedstring=sorted(count.keys(),key=lambda x:(-count[x],order[x]))
print(sortedstring)
result=""
for i in sortedstring:
    result+=i*count[i]
print(result)