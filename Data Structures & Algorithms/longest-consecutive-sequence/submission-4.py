class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        result = 0

        for i in range(len(nums)):
            n_t = nums[i] + 1
            c = 1
            while n_t in nums:
                n_t += 1
                c+=1

            result = max(result,c)

        return result




        