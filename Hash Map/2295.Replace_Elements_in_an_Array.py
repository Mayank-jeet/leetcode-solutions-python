"""
 * LeetCode: 2295 - Replace Elements in an Array
 * Link: https://leetcode.com/problems/replace-elements-in-an-array/
 * Difficulty: Medium
 * Time: O(m+n) where n is the number of elements in the array and m is the number of operations
 * Space: O(n)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        u_map=defaultdict()
        n=len(nums)
        for i in range(n):
            u_map[nums[i]]=i
        for it in operations:
            index=u_map[it[0]]
            u_map.pop(it[0])
            u_map[it[1]]=index
        ans=[0]*n
        for key,val in u_map.items():
            ans[val]=key
        return ans