class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        check = {}

        for i in range(len(nums)):
            n_t = target - nums[i]

            if n_t in check:
                return [check[n_t],i]

            check[nums[i]] = i
        