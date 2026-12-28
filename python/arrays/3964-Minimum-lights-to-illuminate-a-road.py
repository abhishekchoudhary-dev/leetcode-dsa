# Problem: Leetcode 3964 - Minimum lights to illuminate a road
# Difficulty: Medium
# Link: https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/description/
# Time Complexity: O(n log n) due to intervals sorting 
# Space Complexity: O(n) as we use extra position array
# Approach: We use the given illumiation formula to mark the index of the interval of where are the boundaries of the 
# illumination. From these boundaries, we merge intervals to know which positions are illumniated and then mark them
# as 1 for illuminated positions and then we calculates runs of empty positions to know how
# many additional bulbs do we need


import math
class Solution:
    def minLights(self, lights: list[int]) -> int:
        intervals = []
        n = len(lights)
        for i in range(len(lights)):
            if lights[i]!=0:
                intervals.append([max(0,i-lights[i]), min((n-1),i+lights[i])])
        if not intervals:
            return (n+2)//3
        #merge intervals
        intervals.sort(key = lambda x:x[0])
        res = []
        mi,mx = intervals[0]
        for i in range(1,len(intervals)):
            start,end = intervals[i]
            if mx<start:
                res.append([mi,mx])
                mi = start
                mx = end
            else:
                mx = max(mx,intervals[i][1])
    
        res.append([mi,mx])
        #print(res)
        final = [0]*n
        for r in res:
            start,end = r
            for j in range(start,end+1):
                if final[j]==0:
                    final[j]=1
        #k = 0
        req = 0
        run = 0
        for val in final:
            if val==0:
                run+=1
            else:
                req+=(run+2)//3
                run = 0
        if run>0:
            req+=(run+2)//3
        return req
        '''
        #print(final)
        while k < len(final):
            if final[k]==0:
                cnt=0
                j = k
                #while k< len(final) and final[k]==0:
                while j<len(final) and final[j]==0:
                    cnt+=1
                    #k+=1
                    j+=1
                k = j+1
                req += (cnt+2)//3
            k+=1
        return req
        '''
               