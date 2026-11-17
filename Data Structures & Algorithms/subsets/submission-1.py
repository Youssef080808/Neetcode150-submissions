class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        arr = []
        def rec(start, cur):
            if start == len(nums):
                arr.append(cur.copy())
                return
            cur.append(nums[start])
            rec(start+1, cur)
            cur.pop()
            rec(start+1, cur)
        rec(0, [])
        return arr
