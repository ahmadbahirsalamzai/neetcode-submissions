class Solution:
    def jump(self, nums: List[int]) -> int:
        # time: O(n^2)
        # space: O(n)
        cache = {}

        def dfs(i):
            if i in cache:
                return cache[i]
            if i >= len(nums) - 1:
                return 0
            if nums[i] == 0:
                return 10000

            end = i + nums[i] + 1
            res = 10000
            for j in range(i + 1, end):
                res = min(res, 1 + dfs(j))
            cache[i] = res
            return res

        return dfs(0)
