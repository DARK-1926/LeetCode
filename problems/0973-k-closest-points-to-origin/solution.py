import heapq
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        def ans(a):
            return (pow(a[0],2)+pow(a[1],2))**0.5
        arr=[]
        n=len(points)
        for i in range(k):
            heapq.heappush(arr,(-ans(points[i]),points[i]))
        for i in range(k,n):
            a=ans(points[i])
            if a<-arr[0][0]:
                heapq.heappop(arr)
                heapq.heappush(arr,(-ans(points[i]),points[i]))
        return [i[1] for i in arr]
