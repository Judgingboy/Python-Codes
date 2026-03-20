"""
A deque is like a list, but optimized for fast appends and pops from both ends.

Basic Usage

from collections import deque

dq = deque()
"""

from collections import deque
dq = deque()
dq.append(10)
dq.append(20)
print(dq)   # deque([10, 20])
dq.appendleft(5)
print(dq)   # deque([5, 10, 20])
y=dq.pop()      # removes 20
print(y)
dq.popleft()  # removes 5
print(dq)   # deque([10])

"""Deque DOES allow indexing like list, but it's slow:

dq[2]  # works, but not efficient"""