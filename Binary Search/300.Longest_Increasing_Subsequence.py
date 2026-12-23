"""
 * LeetCode: 300 - Longest Increasing Subsequence
 * Link: https://leetcode.com/problems/longest-increasing-subsequence/
 * Difficulty: Medium
 * Time: O(n*log(n)) where n is the number of elements in the array
 * Space: O(n)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
from bisect import bisect_left
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        seq=[]
        n=len(nums)
        for i in range(n):
            it=bisect_left(seq,nums[i])
            if it==len(seq): seq.append(nums[i])
            else: seq[it]=nums[i]
        return len(seq)