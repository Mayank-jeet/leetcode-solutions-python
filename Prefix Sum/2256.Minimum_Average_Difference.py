"""
 * LeetCode: 2256. Minimum Average Difference
 * Link: https://leetcode.com/minimum-average-difference/
 * Difficulty: Medium
 * Time: O(n) where n is size of input vector
 * Space: O(1)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        prefix = 0
        best = float('inf')
        ans = 0
        for i in range(n):
            prefix += nums[i]
            left_avg = prefix // (i + 1)
            right_avg = 0 if i == n - 1 else (total - prefix) // (n - i - 1)
            diff = abs(left_avg - right_avg)
            if diff < best:
                best = diff
                ans = i
        return ans