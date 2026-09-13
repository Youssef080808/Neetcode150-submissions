import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)
        while len(stones) > 1:
            st1 = heapq.heappop(stones)
            st2 = heapq.heappop(stones)
            if st2 < st1:
                heapq.heappush(stones, st2-st1)
            elif st2 > st1:
                heapq.heappush(stones, st1-st2)
        if len(stones) == 1:
            return -stones[0]
        return 0


