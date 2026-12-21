class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # result = defaultdict(list)

        # for i in strs:
        #     count = [0]*26
        #     for c in i:
        #         count[ord(c)-ord('a')] +=1
        #     result[tuple(count)].append(i)

        # return list(result.values())

        result = defaultdict(list)

        for i in strs:
            j = sorted(i)
            
            result["".join(j)].append(i)

        return list(result.values())



        