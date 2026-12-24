"""
 * LeetCode: 3545 - Minimum Deletions for At Most K Distinct Characters
 * Link: https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
 * Difficulty: Easy
 * Time: O(26*log(26)) where n is the number of elements in the array and m is the number of operations
 * Space: O(26)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        m=[0]*26
        for el in s: m[ord(el)-ord('a')]+=1
        m.sort()
        index=0
        while m[index]==0: index+=1
        ans=0
        for i in range(index,26-k): ans+=m[i]
        return ans