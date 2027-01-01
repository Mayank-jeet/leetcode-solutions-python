"""
 * LeetCode: 278 - First Bad Version
 * Link: https://leetcode.com/first-bad-version/
 * Difficulty: Easy
 * Time: O(log(n))
 * Space: O(1)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def firstBadVersion(self, n: int) -> int:
        high,low=n,1
        while low<=high:
            mid=low+(high-low)//2
            result=isBadVersion(mid)
            if result: high=mid-1
            else: low=mid+1
        return low