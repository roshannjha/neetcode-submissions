class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        slow,fast,slow2 = 0 , 0, 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        while slow!=slow2:
            slow = nums[slow]
            slow2 = nums[slow2]

        return slow
                                                                                                       
                                                                                                                                                        
                                                                                                                                                                