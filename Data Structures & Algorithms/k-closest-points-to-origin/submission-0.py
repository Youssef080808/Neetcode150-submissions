import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distance = [[point[0]**2+point[1]**2, point] for point in points]
        heapq.heapify(distance)
        ret = []
        for i in range(k):
            cur = heapq.heappop(distance)
            ret.append(cur[1])
        return ret

        