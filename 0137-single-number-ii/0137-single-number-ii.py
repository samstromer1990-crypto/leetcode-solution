class Solution:
    def singleNumber(self, nums: list[int]) -> int:

        unique = list(set(nums))
        i = 0
        while(i < len(unique)):
        
            temp = nums.count(unique[i])

            if temp > 1 :
                i += 1
                continue
            if temp == 1:
                return unique[i] 
                break
        return 0


        
        