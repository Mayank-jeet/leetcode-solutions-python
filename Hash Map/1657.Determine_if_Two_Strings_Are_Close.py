"""
 * LeetCode: 1657 - Determine if Two Strings Are Close
 * Link: https://leetcode.com/problems/determine-if-two-strings-are-close/
 * Difficulty: Medium
 * Time: O(m+n) where m and n are the lengths of the two strings
 * Space: O(m+n)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def closeStrings(self,word1:str,word2:str)->bool:
        if len(word1)!=len(word2):
            return False
        f1,f2=Counter(word1),Counter(word2)
        if f1.keys()!=f2.keys():
            return False
        return Counter(f1.values())==Counter(f2.values())