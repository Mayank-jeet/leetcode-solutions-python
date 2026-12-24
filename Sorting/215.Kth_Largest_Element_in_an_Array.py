"""
 * LeetCode: 215 - Kth Largest Element in an Array
 * Link: https://leetcode.com/problems/kth-largest-element-in-an-array/
 * Difficulty: Medium
 * Time: O(n*log(k)) where n is the number of elements in the array and k is the input parameter
 * Space: O(k)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        pq=[]
        for el in nums:
            heapq.heappush(pq,el)
            if len(pq)>k:
                heapq.heappop(pq)
        return pq[0]