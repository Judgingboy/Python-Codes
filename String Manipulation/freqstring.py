"""
The input string for example is "programming" and the output should be "rrggmmpoain"
 basically its gonna print the characters with the most frequencies first according 
 to its order here, r:2 and it comes first g:2 it appears second and m:2 appears 3rd and so on..
"""
"""Both functions have used sorted in different ways to achieve the same result."""

from collections import Counter
input="programming"
def sorted_string(s):
    counted=dict(Counter(s))
    #print(counted)
    enumerated=dict((enumerate(s)))
    unique_index={}
    for i,char in enumerated.items():
        if char not in unique_index:
            unique_index[char]=i
    #print(unique_index)
    sorted_chars=sorted(counted.keys(),key=lambda x:(-counted[x],unique_index[x]))
    #print(sorted_chars)
    new_string=""   
    for i in sorted_chars:
        new_string+=i*counted[i]
    return new_string
print(sorted_string(input))

# from collections import Counter
# input="programming"
# freq=Counter(input)
# a=freq.items()

# # visualisation
# for i,j in a:
#     print(i,j,end="\n")

# sorted_items=sorted(a,key=lambda x:(-x[1],input.index(x[0])))
# print(sorted_items)
# result=""
# for i,j in sorted_items:
#     result+=i*j 
# print(result)