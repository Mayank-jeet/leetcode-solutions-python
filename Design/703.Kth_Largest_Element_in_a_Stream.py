"""
 * LeetCode: 703 - Kth Largest Element in a Stream
 * Link: https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
 * Difficulty: Easy
 * Time: O(n*log(n)) for constructor and O(k*log(k)) for add function where n is the number of elements in the array and k if the cutoff value
 * Space: O(n) for constructor and O(k) for add function
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
import random
from bisect import insort

class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        self.cutoff = k
        self.stream = sorted(nums)[-k:]

    def add(self, val: int) -> int:
        insort(self.stream, val)
        if len(self.stream) > self.cutoff:
            self.stream.pop(0)
        return self.stream[0]