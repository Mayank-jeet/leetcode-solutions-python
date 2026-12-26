"""
 * LeetCode: 17 - Letter Combinations of a Phone Number
 * Link: https://leetcode.com/problems/letter-combinations-of-a-phone-number/
 * Difficulty: Medium
 * Time: O(n·3ᵃ·4ᵇ) where n is the length of input string, a is the number of digits in the input string that maps to 3 letters, and b is the number of digits in the input string that maps to 4 letters.
 * Space: O(n·3ᵃ·4ᵇ)
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        u_map={2:"abc",3:"def",4:"ghi",5:"jkl",6:"mno",7:"pqrs",8:"tuv",9:"wxyz"}
        res=[""]
        for el in digits:
            s=u_map[int(el)]
            temp=[]
            for r in res:
                for c in s:
                    temp.append(r+c)
            res=temp
        return res