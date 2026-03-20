"""You are given a string "number" representing a positive
integer and a character digit. Return the resulting string after
removing exactly one occurrence of digit from number(such
that the value of the resulting string in decimal form is
maximized) The test cases are generated such that digit
occurs at least once in the number.
I/P : number = "1321"
digit = 1"
0/P: 321
"""

number = input()
digit = input()
result=[]
for i in range(len(number)):
    if number[i]==digit:
        result.append(int((number[:i]+number[i+1:])))
#print(result) this is for checking all the possible values
print(max(result))
