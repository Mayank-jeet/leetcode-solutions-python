"""
 * LeetCode: 672 - Bulb Switcher II
 * Link: https://leetcode.com/problems/bulb-switcher-ii/
 * Difficulty: Medium
 * Time: O(1)
 * Space: O(1)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses==0 or n==0: return 1
        if n==1: return 2
        if n==2: return 3 if presses==1 else 4
        if presses==1: return 4
        return 7 if presses==2 else 8