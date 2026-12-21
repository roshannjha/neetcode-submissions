class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = {}
        re=[]
        for i in nums:
            if i in result:
                result[i]+=1
            else:
                result[i]=1

        for i in range(k):
            m_key = max(result, key = result.get)
            re.append(m_key)
            result.pop(m_key)

        return re


        
        