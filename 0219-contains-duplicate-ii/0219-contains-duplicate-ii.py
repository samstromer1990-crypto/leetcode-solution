class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        last_seen: dict[int, int] = {}

        for i, val in enumerate(nums):
            if val in last_seen and i - last_seen[val] <= k:
                return True
            last_seen[val] = i

        return False