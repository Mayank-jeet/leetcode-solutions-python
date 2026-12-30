"""
 * LeetCode: 2053 - Kth Distinct String in an Array
 * Link: https://leetcode.com/problems/kth-distinct-string-in-an-array/
 * Difficulty: Easy
 * Time: O(n) where n is size of input vector
 * Space: O(n)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq={}
        for s in arr:
            freq[s]=freq.get(s,0)+1
        for s in arr:
            if freq[s]==1:
                k-=1
                if k==0:
                    return s
        return ""