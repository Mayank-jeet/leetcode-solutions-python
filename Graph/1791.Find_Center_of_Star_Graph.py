"""
 * LeetCode: 1791. Find Center of Star Graph
 * Link: https://leetcode.com/problems/find-center-of-star-graph/
 * Difficulty: Easy
 * Time: O(1)
 * Space: O(1)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        if edges[0][0]==edges[1][0]: return edges[0][0]
        elif edges[0][0]==edges[1][1]: return edges[0][0]
        return edges[0][1]