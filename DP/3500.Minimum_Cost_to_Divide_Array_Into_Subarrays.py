"""
 * LeetCode: 3500 - Minimum Cost to Divide Array Into Subarrays
 * Link: https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
 * Difficulty: Hard
 * Time: O(n^2) where n is the size of the input array
 * Space: O(n)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
from itertools import accumulate
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n=len(nums)
        P=[0]+list(accumulate(nums))
        C=[0]+list(accumulate(cost))
        dp=[float('inf')]*(n+1)
        dp[0]=0
        for j in range(1,n+1):
            for i in range(j):
                dp[j]=min(dp[j],dp[i]+P[j]*(C[j]-C[i])+k*(C[n]-C[i]))
        return dp[n]  