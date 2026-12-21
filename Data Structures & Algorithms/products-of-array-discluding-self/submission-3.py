class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        a1,a2 = [1],[]
        result = []
        p,k = 1,1
        for i in nums:
            a1.append(p*i)
            p = p*i

        for i in nums[::-1]:
            a2.append(k*i)
            k = k*i

        a2 = a2[::-1]
        a2.append(1)

        # print(a1,a2)

        for i in range(len(a1)-1):
            result.append(a1[i]*a2[i+1])

        return result



        

    

# 1 2 8 48
# 48 48 24 6

        