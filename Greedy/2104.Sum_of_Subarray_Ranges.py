"""
 * LeetCode: 2104 - Sum of Subarray Ranges
 * Link: https://leetcode.com/problems/sum-of-subarray-ranges/
 * Difficulty: Medium
 * Time: O(n²)
 * Space: O(1)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans=0
        n=len(nums)
        for i in range(n):
            minimum=nums[i]
            maximum=nums[i]
            for j in range(i,n):
                minimum=min(minimum,nums[j])
                maximum=max(maximum,nums[j])
                ans+=(maximum-minimum)
        return ans