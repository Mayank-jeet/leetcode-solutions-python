"""
 * LeetCode: 532 - K-diff Pairs in an Array
 * Link: https://leetcode.com/problems/k-diff-pairs-in-an-array/
 * Difficulty: Medium
 * Time: O(n*log(n)) where n is the size of the input array
 * Space: O(n)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def findPairs(self,nums:list[int],k:int)->int:
        seen=set()
        used=set()
        for el in nums:
            if el-k in seen:
                used.add(el-k)
            if el+k in seen:
                used.add(el)
            seen.add(el)
        return len(used)