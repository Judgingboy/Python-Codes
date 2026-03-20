def remove(str1,str2):
    unique=set(str2)
    for i in unique:
        str1=str1.replace(i,'')
    return str1

str1="abcdef"
str2="cefz"
print(remove(str1,str2))


# def remove(str1,str2):
#     remove_set=set(str2)
#     result=[]
#     for ch in str1:
#         if ch not in remove_set:
#             result.append(ch)
#     return ''.join(result)

# str1="abcdef"
# str2="cefz"
# print(remove(str1,str2))