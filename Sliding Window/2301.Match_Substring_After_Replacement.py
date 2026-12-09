"""
 * LeetCode: 2301 - Match Substring After Replacement
 * Link: https://leetcode.com/problems/match-substring-after-replacement/
 * Difficulty: Medium
 * Time: O(n·m+k) where n is the length of the input string, m is the length of the substring, and k is the number of mappings
 * Space: O(k) where k is the number of mappings
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def matchReplacement(self,s:str,sub:str,mappings:List[List[str]])->bool:
        pairs={(o,n) for o,n in mappings}
        n,m=len(s),len(sub)
        for i in range(n-m+1):
            if all(sub[j]==s[i+j] or (sub[j],s[i+j]) in pairs for j in range(m)):return True
        return False