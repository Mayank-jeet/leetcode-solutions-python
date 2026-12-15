"""
 * LeetCode: 1992 - Find All Groups of Farmland
 * Link: https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
 * Difficulty: Medium
 * Time: O(m*n) where m and n are the number of rows and columns in the grid
 * Space: O(m*n)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def traverse(self,land,vis,start):
        ans=[start[0],start[1]]
        q=deque([start])
        vis[start[0]][start[1]]=1
        dirs=[(0,1),(1,0)]
        m,n=len(land),len(land[0])
        while q:
            x,y=q.popleft()
            for dx,dy in dirs:
                nx,ny=x+dx,y+dy
                if nx>=m or ny>=n or vis[nx][ny] or not land[nx][ny]:
                    continue
                vis[nx][ny]=1
                q.append((nx,ny))
            if not q:
                ans.extend([x,y])
        return ans

    def findFarmland(self,land):
        m,n=len(land),len(land[0])
        vis=[[0]*n for _ in range(m)]
        res=[]
        for i in range(m):
            for j in range(n):
                if land[i][j]==0:
                    vis[i][j]=1
                elif vis[i][j]:
                    continue
                else:
                    res.append(self.traverse(land,vis,(i,j)))
        return res   