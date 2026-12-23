from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        dict = defaultdict(list)

        for word in strs:
            label = "".join(sorted(word))
            dict[label].append(word)
        return list(dict.values())