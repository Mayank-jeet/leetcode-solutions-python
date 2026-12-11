"""
 * LeetCode: 120 - Triangle
 * Link: https://leetcode.com/problems/triangle/
 * Difficulty: Medium
 * Time: O(n²)
 * Space: O(n)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n=len(triangle)
        dp=[float('inf')]*n
        dp[0]=triangle[0][0]
        for i in range(1,n):
            for j in range(i,-1,-1):
                left=float('inf')
                right=float('inf')
                if j>0: left=dp[j-1]
                if j<i: right=dp[j]
                dp[j]=min(right,left)+triangle[i][j]
        return min(dp)