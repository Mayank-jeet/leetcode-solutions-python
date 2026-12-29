"""
 * LeetCode: 3530 - Maximum Profit from Valid Topological Order in DAG
 * Link: https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
 * Difficulty: Hard
 * Time: O(n·2^n + E) where n is the number of nodes and E is the number of edges in the graph
 * Space: O(2^n)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def maxProfit(self,n:int,edges:List[List[int]],score:List[int])->int:
        need=[0]*n
        for u,v in edges:
            need[v]|=1<<u
        dp=[-1]*(1<<n)
        dp[0]=0
        for mask in range(1<<n):
            if dp[mask]<0:
                continue
            pos=bin(mask).count("1")+1
            for i in range(n):
                used=mask&(1<<i)
                ready=(mask&need[i])==need[i]
                if not used and ready:
                    nxt=mask|(1<<i)
                    dp[nxt]=max(dp[nxt],dp[mask]+pos*score[i])
        return dp[-1]