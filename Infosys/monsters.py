"""

While playing an RPG game, you were assigned to complete
one of the hardest quests in this game. There are n monsters
you'll need to defeat in this quest. Each monster i is
described with two integer numbers - poweri and bonusi. To
defeat this monster, you'll need at least poweri experience
points. If you try fighting this monster without having enough
experience points, you lose immediately. You will also gain
bonusi experience points if you defeat this monster. You can
defeat monsters in any order. The quest turned out to be very
hard - you try to defeat the monsters but keep losing
repeatedly. Your friend told you that this quest is impossible
to complete. Knowing that, you're interested, what is the
maximum possible number of monsters you can defeat?

Input: The first line contains an integer, n, denoting the
number of monsters. The next line contains an integer, e,
denoting your initial experience. Each line i of the n

subsequent lines (where 0 ≤ i < n) contains an integer,
poweri, which represents power of the corresponding
monster. Each line i of the n subsequent lines (where 0 <=i <
n) contains an integer, bonusi, which represents bonus for
defeating the corresponding monster.
2 ->n
123 ->e
78 ->power i
130 ->power i
10 ->bonus i
0 ->bonus i

Output :
2
"""

n=int(input())
e=int(input())
p=[int(input()) for _ in range(n)]
b=[int(input()) for _ in range(n)]
monsters=(sorted(zip(p, b)))
count=0
for power , bonus in monsters:
    if power>e:
        break
    e+=bonus
    count+=1
print(count)