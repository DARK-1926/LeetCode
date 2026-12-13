import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        a=Counter(nums)
        b=list(a)
        s=[]
        for i in range(k):
            heapq.heappush(s,(a[b[i]],b[i]))
        for i in range(k,len(a)):
            if s[0][0]<a[b[i]]:
                heapq.heapreplace(s,(a[b[i]],b[i]))
        return [i[1] for i in s]
