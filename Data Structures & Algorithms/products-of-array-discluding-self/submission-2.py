class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pre = [1]*n
        post = [1]*n
        #1,1,2,8
        #48,24,6,1
        for i in range(1,n):
            pre[i] =pre[i-1]* nums[i-1]

        for j in range(n-2,-1,-1):
            post[j] = post[j+1]*nums[j+1]

        result = [pre[i] * post[i] for i in range(n)]

        return result

    

# 1 2 8 48
# 48 48 24 6

        