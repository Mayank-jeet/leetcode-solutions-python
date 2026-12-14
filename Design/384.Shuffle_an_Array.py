"""
 * LeetCode: 384 - Shuffle an Array
 * Link: https://leetcode.com/problems/shuffle-an-array/
 * Difficulty: Medium
 * Time: O(n) for each operation
 * Space: O(n)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
import random
class Solution:
    def __init__(self,nums:List[int]):
        self.original=nums[:]
        self.arr=nums[:]
        
    def reset(self)->List[int]:
        self.arr=self.original[:]
        return self.arr

    def shuffle(self)->List[int]:
        n=len(self.arr)
        for i in range(n-1,0,-1):
            j=random.randint(0,i)
            self.arr[i],self.arr[j]=self.arr[j],self.arr[i]
        return self.arr
