class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #112848
    #48482461
        one,two,result = [1],[],[]
        p,k = 1,1

        for i in nums:
            one.append(p*i)
            p = p*i

        for i in nums[::-1]:
            two.append(k*i)
            k= k*i

        two = two[::-1]
        two.append(1)

        for i in range(len(nums)):
            result.append(one[i]*two[i+1])


        return result



        