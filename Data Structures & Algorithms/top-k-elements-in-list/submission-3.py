class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}
        result = []

        for i in nums:
            if i in count:
                count[i]+=1
            else:
                count[i] = 1

        

        for j in range(k):
            p = 0
            k = 0
            for key,value in count.items():
                if value>p:
                    k = key
                    p = value
            result.append(k)
            del count[k]

        return result





        
       

        



        
        