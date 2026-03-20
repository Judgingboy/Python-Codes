# n,m=map(int,input().split())
# print (n,m)


# a=list(map(int,input().split()))
# print (a)

    # for i in range(0,26,4):
    #     print(i)
    # str1 = "Hello, World!"
    # print(str1[0:4])

def minion_game(string):
    # your code goes here
    count_stuart=0
    count_kevin=0
    vowels="AEIOU"
    for i in range(len(string)):
        if string[i] in vowels:
            count_kevin += len(string)-i
        else:
            count_stuart += len(string)-i
    print(count_kevin,count_stuart)
    if count_kevin>count_stuart:
        print(f"Kevin {count_kevin}")
    elif count_kevin<count_stuart:
        print(f"Stuart {count_stuart}")
    else:
        print("Draw")
    


s = input()
minion_game(s)