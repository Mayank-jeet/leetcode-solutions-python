"""
 * LeetCode: 3842 - Toggle Light Bulbs
 * Link: https://leetcode.com/problems/toggle-light-bulbs/
 * Difficulty: Easy
 * Time: O(n) where n is the length of input array.
 * Space: O(n)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        u_map=Counter(bulbs)
        res=[]
        for key,val in u_map.items():
            if val%2!=0: res.append(key)
        res.sort()
        return res