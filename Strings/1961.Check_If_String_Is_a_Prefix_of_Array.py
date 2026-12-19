"""
 * LeetCode: 1961 - Check If String Is a Prefix of Array
 * Link: https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
 * Difficulty: Easy
 * Time: O(n) where n is the number of characters in the string
 * Space: O(1)
 """
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        dup=""
        n=len(s)
        for el in words:
            dup+=el
            if dup==s: return True
            elif len(dup)>=n: return False
        return False