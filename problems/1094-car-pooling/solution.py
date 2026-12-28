class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        trips.sort(key=lambda x: x[1])
        heap = []
        curr = 0
        for passengers, start, end in trips:
            while heap and heap[0][0] <= start:
                destination, count = heapq.heappop(heap)
                curr -= count
            curr += passengers
            if curr > capacity:
                return False
            heapq.heappush(heap, (end, passengers))
        return True
