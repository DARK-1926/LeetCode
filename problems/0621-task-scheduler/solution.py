class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        ha={}
        freq=Counter(tasks)
        time=0
        while freq:
            available = [i for i in freq if i not in ha or ha[i] <= time]

            if available:
                i = max(available, key=lambda x: freq[x])
                time += 1
                ha[i] = time + n
                freq[i] -= 1
                if freq[i] == 0:
                    del freq[i]
            else:
                time += 1
        return time
