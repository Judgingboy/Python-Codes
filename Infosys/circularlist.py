arr=[7, 8, 5, 5, 9, 2, 2, 0, 1, 6]
n=len(arr)
k=int(input("Enter the number of rotations: "))
rotated=[]
for i in range(n):
    rotated.append(arr[(i-k)%n])
print("Rotated array:", rotated)

#[1, 6, 7, 8, 5, 5, 9, 2, 2, 0]

#Using List Comprehension

rotated_lc=[arr[(i - k) % n] for i in range(n)]
print("Rotated array using list comprehension:", rotated_lc)