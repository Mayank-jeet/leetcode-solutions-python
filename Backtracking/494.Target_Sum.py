"""
 * LeetCode: 494 - Target Sum
 * Link: https://leetcode.com/problems/brace-expansion-ii/
 * Difficulty: Medium
 * Time: O(2^n) where n is the length of the input array.
 * Space: O(2^n) for the recursion stack
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
from functools import cache
class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        @cache
        def check(index: int,total: int)->int:
            if index==len(nums):
                return 1 if total==target else 0
            return check(index+1,total+nums[index])+check(index+1,total-nums[index])
        return check(0,0)