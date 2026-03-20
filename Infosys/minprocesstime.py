"""Leetcode 2895"""

# processorTime=[8,10]
# tasks=[2,2,3,1,8,7,4,5]
def min_process_time(processorTime, tasks):
    processorTime.sort()
    tasks.sort(reverse=True)
    j=0
    ans=0
    for i in processorTime:
        for _ in range(4):
            ans=max(ans, i+tasks[j])
            j+=1
    return(ans)