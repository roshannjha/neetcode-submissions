class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        

        for index,i in enumerate(nums):
            new_t = target - nums[index]
            if new_t in seen:
                return [seen[new_t],index]
            seen[i]=index

