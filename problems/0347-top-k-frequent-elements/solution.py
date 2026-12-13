import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        a=Counter(nums)
        s=[]
        for i in a:
            heapq.heappush(s,(a[i],i))
        return [i[1] for i in heapq.nlargest(k,s)]
