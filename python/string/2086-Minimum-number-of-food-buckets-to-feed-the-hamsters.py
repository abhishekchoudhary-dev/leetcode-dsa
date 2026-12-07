 
# Problem: Leetcode 2086 - Minimum number of food buckets to feed the hamsters
# Difficulty: Medium
# Link: https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/description/
# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: naive approach is at the bottom where we check each possible value which is bad.
# otherwise we use a WHILE loop and if we do count food bucket somewhere we just make a jump of two positions
# as we know that next two positions we have satisfied. If there is an H and position behind is empty we increment by 1
# and dont make the two jump and if none of the situations match then that means we found an HHH and we return -1


class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        #i always have to place for each hamster or it doesnt work
        #simplier while loop to jump
        cnt = 0
        i = 0
        n = len(hamsters)
        while i < n:
            if hamsters[i]=='H':
                if i<n-1 and hamsters[i+1]==".":
                    cnt+=1
                    i+=2
                elif i>0 and hamsters[i-1] ==".":
                    cnt+=1
                else:
                    return -1
            i+=1
        return cnt
        '''
        cnt = 0
        hamsters = [char for char in hamsters]
        if len(hamsters) == 1:
            if hamsters[0]=='H':
                return -1
            else:
                return 0
        for i in range(len(hamsters)):
            if hamsters[i]=='H':
                if i==0 and hamsters[i+1]=='H':
                    return -1
                if i==len(hamsters)-1:
                    if hamsters[i-1]=='H':
                        return -1
                    else:
                        if hamsters[i-1]=='.':
                            cnt+=1
                #must keep a food bucket
                if i>0 and hamsters[i-1]=='F':
                    continue
                if i< len(hamsters)-1 and hamsters[i+1]==".":
                    hamsters[i+1] = 'F' #set it
                    cnt+=1
                    continue
                if i< len(hamsters)-1 and hamsters[i+1] =='H':
                    if hamsters[i-1] == '.':
                        cnt+=1
                    elif hamsters[i-1]=='H':
                        return -1
        return cnt
        '''
              