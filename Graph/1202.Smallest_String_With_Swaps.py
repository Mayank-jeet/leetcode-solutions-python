"""
 * LeetCode: 1202 - Smallest String With Swaps
 * Link: https://leetcode.com/problems/smallest-string-with-swaps/
 * Difficulty: Medium
 * Time: O(n*log(n+P)) where n is the length of the string and P is the number of pairs
 * Space: O(n+P)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n=len(s)
        adj=[[] for _ in range(n)]
        for a,b in pairs:
            adj[a].append(b)
            adj[b].append(a)
        res=list(s)
        vis=[0]*n
        for i in range(n):
            if vis[i]: continue
            chunk=[]
            idx=[]
            q=deque([i])
            vis[i]=1
            while q:
                node=q.popleft()
                chunk.append(s[node])
                idx.append(node)
                for it in adj[node]:
                    if not vis[it]:
                        q.append(it)
                        vis[it]=1
            chunk.sort()
            idx.sort()
            for k in range(len(idx)): res[idx[k]]=chunk[k]
        return ''.join(res) 