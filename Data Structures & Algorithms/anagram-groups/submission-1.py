class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        k=1
        result = []
        while len(strs)!=0:
            i = strs[0]
            sub_result = [i]
            for j in strs[1:]:
                if sorted(i)==sorted(j):
                    sub_result.append(j)
                    strs.remove(j)
            strs.remove(i)
            result.append(sub_result)

        return result


        