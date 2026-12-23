"""
 * LeetCode: 2262 - Total Appeal of A String
 * Link: https://leetcode.com/problems/total-appeal-of-a-string/
 * Difficulty: Hard
 * Time: O(n) where n is size of input vector
 * Space: O(1)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def appealSum(self, s: str) -> int:
        ans,curr=0,0
        u_map=defaultdict(lambda: -1)
        n=len(s)
        for i in range(n):
            curr+=i-u_map[s[i]]
            ans+=curr
            u_map[s[i]]=i
        return ans