"""
 * LeetCode: 969 - Pancake Sorting
 * Link: https://leetcode.com/problems/pancake-sorting/
 * Difficulty: Medium
 * Time: O(n^2)
 * Space: O(1)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def pancakeSort(self, arr):
        res=[]
        for x in range(len(arr),0,-1):
            i=arr.index(x)
            arr[:i+1]=arr[:i+1][::-1]
            res.append(i+1)
            arr[:x]=arr[:x][::-1]
            res.append(x)
        return res