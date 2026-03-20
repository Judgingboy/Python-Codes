n=int(input())
word_count={}
orderofappearance=[]
for i in range(n):
    word=input()
    if word in word_count:
        word_count[word]+=1
    else:
        word_count[word]=1
        orderofappearance.append(word)        
print(len(orderofappearance))
for word in orderofappearance:
    print(word_count[word],end=' ')