"""
 * LeetCode: 740 - Delete and Earn
 * Link: https://leetcode.com/problems/delete-and-earn/
 * Difficulty: Medium
 * Time: O(n+k*log(k)) where n is the length of nums and k is the number of unique elements in nums
 * Space: O(k)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        m=defaultdict(int)
        for el in nums:
            m[el]+=1
        take,skip,prev=0,0,-1
        for val,cnt in sorted(m.items()):
            gain=val*cnt
            best=max(take,skip)
            if val==prev+1: take=skip+gain
            else: take=best+gain
            skip=best
            prev=val
        return max(take,skip)