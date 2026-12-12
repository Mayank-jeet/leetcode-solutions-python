""" 
 * LeetCode: 3732 - Maximum Product of Three Elements After One Replacement
 * Link: https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/
 * Difficulty: Medium
 * Time: O(n) where n is the size of the input array
 * Space: O(1)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first=float('-inf')
        second=float('-inf')
        for el in nums:
            if abs(el)>=first:
                second=first
                first=abs(el)
            elif abs(el)>=second:
                second=abs(el)
        return first*second*100000