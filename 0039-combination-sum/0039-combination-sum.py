class Solution:
    def combinationSum(self, candidates, target):

        ans = []
        current = []

        def solve(start, target):

            if target == 0:
                ans.append(current.copy())
                return

            for i in range(start, len(candidates)):

                if candidates[i] > target:
                    continue

                current.append(candidates[i])

                solve(i, target - candidates[i])

                current.pop()

        solve(0, target)

        return ans