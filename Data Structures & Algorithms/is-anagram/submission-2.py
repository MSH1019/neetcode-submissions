from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        history1 = defaultdict(int)
        history2 = defaultdict(int)

        for i in s:
            history1[i] +=1
        for k in t:
            history2[k] +=1

        return history1==history2