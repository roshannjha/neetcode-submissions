class Solution:
    def findMin(self, nums: List[int]) -> int:

        # n = len(nums)

        # left,right = 0,n-1

        # while left<right:
        #     mid = int((left+right+1)/2) #l=3,r=2,m=6 , 34567812 , 51234 , 234561 , 612345 

        #     if nums[left]<nums[right]:
        #         return nums[0]

        #     elif nums[left]>nums[mid]:
        #         right = mid

        #     elif nums[left]<nums[mid]:
        #         left = mid+1

        #     else:
        #         if right == 1:
        #             if nums[left] > nums[right]:
        #                 return nums[right]

        #             else:
        #                 return nums[left]


        left,right = 0, len(nums)-1

        while nums[left]>nums[right]:
            nums.insert(0, nums.pop())

        return nums[0]








        

        
        