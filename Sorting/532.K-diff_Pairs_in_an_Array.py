"""
 * LeetCode: 532 - K-diff Pairs in an Array
 * Link: https://leetcode.com/problems/k-diff-pairs-in-an-array/
 * Difficulty: Medium
 * Time: O(n*log(n)) where n is the size of the input array
 * Space: O(1)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def findPairs(self,nums:list[int],k:int)->int:
        ans=0
        nums.sort()
        n=len(nums)
        for i in range(n):
            if i>0 and nums[i]==nums[i-1]: continue
            low,high=i+1,n-1
            target=k+nums[i]
            while low<=high:
                middle=low+(high-low)//2
                if nums[middle]==target:
                    ans+=1
                    break
                elif nums[middle]>target: high=middle-1
                else: low=middle+1
        return ans