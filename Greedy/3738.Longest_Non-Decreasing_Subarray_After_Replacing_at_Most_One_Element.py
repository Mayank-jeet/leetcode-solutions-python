"""
 * LeetCode: 3738 - Longest Non-Decreasing Subarray After Replacing at Most One Element
 * Link: https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
 * Difficulty: Medium
 * Time: O(n)
 * Space: O(1)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def subCount(self,nums,index):
        n=len(nums)
        count=1
        while index<n-1 and nums[index]<=nums[index+1]:
            count+=1
            index+=1
        return count,index

    def longestSubarray(self,nums):
        n=len(nums)
        count=1
        start=-1
        for i in range(n-1):
            if nums[i]<=nums[i+1]: count+=1
            else:
                start=i
                break
        if start==-1: return n
        ans=count+1
        prev=count
        while start<n-1:
            curLen,curEnd=self.subCount(nums,start+1)
            ans=max(ans,max(prev,curLen)+1)
            if start+2<n and nums[start]<=nums[start+2]:
                restLen,_=self.subCount(nums,start+2)
                ans=max(ans,prev+1+restLen)
            if prev>=2 and nums[start-1]<=nums[start+1]: ans=max(ans,prev+curLen)
            prev=curLen
            start=curEnd
        return ans