"""
 * LeetCode: 2060 - Check if an Original String Exists Given Two Encoded Strings
 * Link: https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/
 * Difficulty: Hard
 * Time: O(nmD*L) where m and n are the dimensions of the grid and D is the maximum difference in lengths
 * Space: O(nmD)
"""
from collections import deque, defaultdict, Counter
from linecache import cache
from typing import List, Optional
import heapq
class Solution:
    def possiblyEquals(self,s1:str,s2:str)->bool:
        n,m=len(s1),len(s2)
        @cache
        def solve(i,j,d):
            if i==n and j==m:
                return d==0
            if i<n and s1[i].isdigit():
                num,k=0,i
                while k<n and s1[k].isdigit():
                    num=num*10+int(s1[k])
                    k+=1
                    if solve(k,j,d+num):
                        return True
                return False
            if j<m and s2[j].isdigit():
                num,k=0,j
                while k<m and s2[k].isdigit():
                    num=num*10+int(s2[k])
                    k+=1
                    if solve(i,k,d-num):
                        return True
                return False
            if d>0:
                return j<m and solve(i,j+1,d-1)
            if d<0:
                return i<n and solve(i+1,j,d+1)
            return i<n and j<m and s1[i]==s2[j] and solve(i+1,j+1,0)
        return solve(0,0,0) 