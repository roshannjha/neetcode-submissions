class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = {}
        re=[]
        for i in nums:
            if i in result:
                result[i]+=1
            else:
                result[i]=1

        for i,j in result.items():
            re.append([j,i])
        re.sort()

        res = []

        while k!=0:
            res.append(re.pop()[1])
            k-=1
        return res

        



        
        