"""
 * LeetCode: 319 - Bulb Switcher
 * Link: https://leetcode.com/problems/bulb-switcher/
 * Difficulty: Medium
 * Time: O(1)
 * Space: O(1)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(n**0.5)