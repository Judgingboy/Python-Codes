"""You are given a list of words like:

["eat", "tea", "tan", "ate", "nat", "bat"]


You have to group together the words that are anagrams."""

from collections import defaultdict
def group_anagrams(words):
    anagrammap=defaultdict(list)
    for i in words:
        key=''.join(sorted(i))
        anagrammap[key].append(i)
        print(anagrammap)
    return list(anagrammap.values())
lst=["eat", "tea", "tan", "ate", "nat", "bat"]
print(group_anagrams(lst))