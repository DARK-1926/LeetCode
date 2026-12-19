import heapq
class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        arr=[]
        r=len(matrix)
        c=len(matrix[0])
        n=len(matrix)*len(matrix[0])
        if n==1 and k==1:
            return matrix[0][0]
        k=(n-k)+1
        for i in range(k):
            heapq.heappush(arr,matrix[i//(r)][i%(c)])
        for j in range(k,n):
            ele=matrix[j//(r)][j%(c)]
            if arr[0]<ele:
                heapq.heappop(arr)
                heapq.heappush(arr,ele)
        return arr[0]
