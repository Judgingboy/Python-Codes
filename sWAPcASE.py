def swap_case(s):
    new_s=[]
    for i in s:
        if i.isalnum():
            if i.islower():
                new_s.append(i.upper())
            elif i.isupper():
                new_s.append(i.lower())
            else:
                new_s.append(i)
        else:
            new_s.append(i)
    new_string="".join(new_s)
    return new_string

s = input()
result = swap_case(s)
print(result)