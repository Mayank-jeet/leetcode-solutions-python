"""
 * LeetCode: 3983 - Subsequence After One Replacement
 * Link: https://leetcode.com/problems/subsequence-after-one-replacement/
 * Difficulty: Medium
 * Time: O(n+m) where n is the length of s and m is the length of t
 * Space: O(n) 
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def canMakeSubsequence(self,s:str,t:str)->bool:
        n,m=len(s),len(t)
        pre=[m+1]*(n+1)
        suf=[-1]*(n+1)
        pre[0]=0
        j=0
        for i in range(n):
            while j<m and t[j]!=s[i]:
                j+=1
            if j==m:
                break
            j+=1
            pre[i+1]=j
        suf[n]=m
        j=m-1
        for i in range(n-1,-1,-1):
            while j>=0 and t[j]!=s[i]:
                j-=1
            if j<0:
                break
            suf[i]=j
            j-=1
        for i in range(n):
            if pre[i]<suf[i+1]:
                return True
        return False    