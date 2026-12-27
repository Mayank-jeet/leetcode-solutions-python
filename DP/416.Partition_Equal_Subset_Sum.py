"""
 * LeetCode: 416 - Partition Equal Subset Sum
 * Link: https://leetcode.com/problems/partition-equal-subset-sum/
 * Difficulty: Medium
 * Time: O(n*target) where n is the number of elements in nums and target is the sum of nums divided by 2
 * Space: O(n*target)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total=sum(nums)
        if total%2!=0:
            return False
        target=total//2
        n=len(nums)
        dp=[[False]*(target+1) for _ in range(n)]
        for i in range(n): dp[i][0]=True
        if nums[0]<=target: dp[0][nums[0]]=True
        for i in range(1,n):
            for j in range(1,target+1):
                notTake=dp[i-1][j]
                take=False
                if nums[i]<=j: take=dp[i-1][j-nums[i]]
                dp[i][j]=take|notTake
        return dp[n-1][target]