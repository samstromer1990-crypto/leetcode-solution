from typing import List

class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        output = []

        def backtrack(start, current, remaining):
            if remaining == 0:
                output.append(current.copy())
                return

            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                if candidates[i] > remaining:
                    break

                current.append(candidates[i])

                backtrack(i + 1, current, remaining - candidates[i])

                current.pop()

        backtrack(0, [], target)
        return output