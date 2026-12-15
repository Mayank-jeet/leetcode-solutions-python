"""
 * LeetCode: 343 - Integer Break
 * Link: https://leetcode.com/problems/integer-break/
 * Difficulty: Medium
 * Time: O(n) where n is the input number
 * Space: O(1)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def integerBreak(self, n: int) -> int:
        if n<=3: return n-1
        prod=1
        while n>4:
            prod*=3
            n-=3
        return prod*n