# enumerate() can be used in the brackets problem for the 
# purpose of tracking the index of each character in the
# input string while iterating through it. 
# This is particularly useful for identifying the positions of opening and closing brackets, 
# which can help in determining whether the brackets are balanced and properly nested.

# def isBalanced(s):
#     stack = []
#     brackets={'(':' )', '{':' }', '[':' ]'}
#     for i in s:
#         if i in brackets.keys():
#             stack.append(i)
#         else:
#             if stack:
#                 top=stack.pop()
#                 if i!=brackets[top]:
#                     return "NO"            
#             else:
#                 return "NO"
        
    


# if __name__ == '__main__':

#     t = int(input().strip())

#     for t_itr in range(t):
#         s = input()
#         result = isBalanced(s)

def isBalanced(s):
    stack = []
    brackets={'(':')', '{':'}', '[':']'}
    for i in s:
        if i in brackets.keys():
            stack.append(i)
        else:
            if stack:
                top=stack.pop()                
                if brackets[top]!=i:
                    print("here")
                    return "NO"            
            else:
                return "NO"
    if stack:
        return "NO"
    else:
        return "YES"


arr=list(map(str, input().strip().split()))
lst=[]
for brk in arr:
    lst.append(isBalanced(brk))
print(''.join(lst))#     print(result)


