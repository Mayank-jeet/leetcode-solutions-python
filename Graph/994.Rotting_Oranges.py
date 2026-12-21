"""
 * LeetCode: 994 - Rotting Oranges
 * Link: https://leetcode.com/problems/rotting-oranges/
 * Difficulty: Medium
 * Time: O(m*n) where m and n are the dimensions of the grid
 * Space: O(m*n)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def orangesRotting(self,grid:list[list[int]])->int:
        m,n=len(grid),len(grid[0])
        vis=[[False]*n for _ in range(m)]
        q=deque()
        count=0
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1:
                    count+=1
                elif grid[i][j]==2:
                    q.append((i,j))
                    vis[i][j]=True
        ans=0
        dx=[0,0,1,-1]
        dy=[1,-1,0,0]
        while q and count:
            nodes=len(q)
            for _ in range(nodes):
                x,y=q.popleft()
                for j in range(4):
                    newX,newY=x+dx[j],y+dy[j]
                    if newX<0 or newX>=m or newY<0 or newY>=n or vis[newX][newY] or grid[newX][newY]==0:
                        continue
                    q.append((newX,newY))
                    vis[newX][newY]=True
                    count-=1
            ans+=1
        if count!=0:
            return -1
        return ans