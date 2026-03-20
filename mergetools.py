def merge_the_tools(string, k):
    # your code goes here
    start=0
    end=k
    while end<=len(string):
        temp=string[start:end]
        list_temp=list(dict.fromkeys(temp))
        print("".join(list_temp))
        start+=k
        end+=k


string, k = input(), int(input())
merge_the_tools(string, k)
