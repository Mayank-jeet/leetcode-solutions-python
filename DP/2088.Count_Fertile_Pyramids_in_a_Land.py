"""
 * LeetCode: 2088 - Count Fertile Pyramids in a Land
 * Link: https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
 * Difficulty: Hard
 * Time: O(m*n) where m and n are the number of rows and columns in the grid
 * Space: O(m*n)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def countPyramids(self,grid:List[List[int]])->int:
        def count(g):
            m,n=len(g),len(g[0])
            dp=[[0]*n for _ in range(m)]
            res=0
            for i in range(m-1,-1,-1):
                for j in range(n):
                    if not g[i][j]:
                        continue
                    if i==m-1 or j==0 or j==n-1:
                        dp[i][j]=1
                    else:
                        dp[i][j]=min(dp[i+1][j-1],dp[i+1][j],dp[i+1][j+1])+1
                    res+=dp[i][j]-1
            return res
        return count(grid)+count(grid[::-1])