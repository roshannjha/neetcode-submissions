class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = {}

        for i in range(len(nums)):
            n_t = target -nums[i]
            if nums[i] in result:
                return [result[nums[i]],i]
            result[n_t] = i

        # return [result[n_t],i]