"""
 * LeetCode: 16 - 3Sum Closest
 * Link: https://leetcode.com/problems/3sum-closest/
 * Difficulty: Medium
 * Time: O(n²)
 * Space: O(1)
 """
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        closest=float('inf')
        ans=-1
        nums.sort()
        n=len(nums)
        for i in range(n):
            left,right=i+1,n-1
            while left<right:
                sum=nums[i]+nums[left]+nums[right]
                if abs(sum-target)<closest:
                    closest=abs(sum-target)
                    ans=sum
                if sum<target: left+=1
                else: right-=1
            if ans==target: return ans
        return ans