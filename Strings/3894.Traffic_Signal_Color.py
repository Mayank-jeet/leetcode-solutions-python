"""
 * LeetCode: 3894. Traffic Signal Color
 * Link: https://leetcode.com/problems/traffic-signal-color/
 * Difficulty: Easy
 * Time: O(1)
 * Space: O(1)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer==0: return "Green"
        elif timer==30: return "Orange"
        elif timer>30 and timer<=90: return "Red"
        return "Invalid"