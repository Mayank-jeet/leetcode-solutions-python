"""
 * LeetCode: 3964 - Minimum Lights to Illuminate a Road
 * Link: https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
 * Difficulty: Medium
 * Time: O(n) where n is the length of the input array
 * Space: O(n) for the illuminated array
"""
from collections import deque, defaultdict, Counter
from typing import List, Optional
import heapq
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        illuminated=[0]*n
        for i in range(n):
            if lights[i]==0: continue
            v=min(lights[i],n-1)
            back=max(0,i-v)
            illuminated[back]=max(illuminated[back],lights[i]+1)
            illuminated[i]=lights[i]+1
        count,ans=0,0
        i=0
        while i<n:
            count=max(count,illuminated[i])
            if count==0:
                ans+=1
                if i+1<n: count=max(count,illuminated[i+1]-2)
                if i+2<n: count=max(count,illuminated[i+2]-1)
                i+=3
            else:
                count-=1
                i+=1
        return ans