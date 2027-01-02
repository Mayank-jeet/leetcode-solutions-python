"""
 * LeetCode: 1796 - Second Largest Digit in a String
 * Link: https://leetcode.com/problems/second-largest-digit-in-a-string/
 * Difficulty: Easy
 * Time: O(n) where n is the length of the string s
 * Space: O(1)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def secondHighest(self, s: str) -> int:
        first,second=-1,-1
        for el in s:
            if ord(el)>57: continue
            if ord(el)-48>first:
                second=first
                first=ord(el)-48
            elif ord(el)-48>second and ord(el)-48!=first:
                second=ord(el)-48
        return second