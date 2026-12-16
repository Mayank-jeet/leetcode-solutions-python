"""
 * LeetCode: 650 - 2 Keys Keyboard
 * Link: https://leetcode.com/problems/2-keys-keyboard/
 * Difficulty: Medium
 * Time: O(n)
 * Space: O(1)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def minSteps(self, n: int) -> int:
        steps,factor=0,2
        while n>1:
            while n%factor==0:
                steps+=factor
                n/=factor
            factor+=1
        return steps