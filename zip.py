a=[3,2,1]
b=['a','b','c']
zipped=dict(sorted(zip(a,b),key=lambda x:x[0]))
print(zipped)

# Output: {1: 'c', 2: 'b', 3: 'a'}

unzip=[(1,'c'),(2,'b'),(3,'a')]
number,letter=zip(*unzip)
print(number)
print(letter)