"""
 * LeetCode: 3872. Longest Arithmetic Sequence After Changing At Most One Element
 * Link: https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
 * Difficulty: Medium
 * Time: O(n) where n is length of input list
 * Space: O(n)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def longestArithmetic(self,nums:list[int])->int:
        n=len(nums)
        pref=[2]*n
        suff=[2]*n
        pref[0]=1
        suff[n-1]=1
        count=2
        for i in range(1,n-1):
            pref[i]=count
            if nums[i-1]-nums[i]!=nums[i]-nums[i+1]:
                count=2
            else:
                count+=1
        pref[n-1]=count
        count=2
        for i in range(n-2,0,-1):
            suff[i]=count
            if nums[i+1]-nums[i]!=nums[i]-nums[i-1]:
                count=2
            else:
                count+=1
        suff[0]=count
        ans=3
        for i in range(n):
            ans=max(ans,pref[i])
            if i<n-1:
                ans=max(ans,pref[i]+1)
            if i>0:
                ans=max(ans,suff[i]+1)
        for i in range(1,n-1):
            if nums[i-1]-nums[i]==nums[i]-nums[i+1]:
                ans=max(ans,suff[i]+pref[i]-1)
            else:
                diff=nums[i+1]-nums[i-1]
                if diff%2!=0:
                    continue
                d=diff//2
                left=1
                right=1
                if i>=2 and nums[i-1]-nums[i-2]==d:
                    left=pref[i-1]
                if i+2<n and nums[i+2]-nums[i+1]==d:
                    right=suff[i+1]
                ans=max(ans,left+1+right)
        return ans