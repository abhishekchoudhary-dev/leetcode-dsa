# Problem: Leetcode 1031- Maximum sum of two non overlapping subarrays
# Difficulty: Medium
# Link: https://leetcode.com/problems/maximum-sum-of-two-non-overlapping-subarray/description/
# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: There are basically non overlapping subarrays and we dont know which way so we first check if first comes before second
# and then second comes before first. The idea was correct and my solution is in the right direction but the 
# problem is that i assumed that after first is selected i choose second separately instead of checking all possible positions.
# so i make them disjoint. But this is more dynamic programming solution where we calculate first sum for every position
# and the corresponding second sum for that position and keep the maximum sum. then we run the other way where we take second at every position
# and the correconding first sum at every position and again update our max variable

class Solution:
    def maxSumTwoNoOverlap(self, nums: list[int], firstLen: int, secondLen: int) -> int:
        n = len(nums)
        #my idea was fine but main thing is to 
        # take the sum from every position because
        # we dont know if a split is the best idea
        mx1 = mx2 = first = second = 0
        prefix_sum = [0]
        for i in range(len(nums)):
            prefix_sum.append(prefix_sum[-1]+nums[i])
        max_total_sum = 0
      
        # Case 1: First array comes before second array
        max_first_sum = 0
        # Iterate through possible ending positions for the second array
        for end_of_second in range(firstLen + secondLen, n + 1):
            # Update max sum of first array that can fit before current position
            start_of_second = end_of_second - secondLen
            end_of_first = start_of_second
            start_of_first = end_of_first - firstLen
            current_first_sum = prefix_sum[end_of_first] - prefix_sum[start_of_first]
            max_first_sum = max(max_first_sum, current_first_sum)
          
            # Calculate sum of second array at current position
            current_second_sum = prefix_sum[end_of_second] - prefix_sum[start_of_second]
          
            # Update maximum total sum
            max_total_sum = max(max_total_sum, max_first_sum + current_second_sum)
      
        # Case 2: Second array comes before first array
        max_second_sum = 0
        # Iterate through possible ending positions for the first array
        for end_of_first in range(secondLen + firstLen, n + 1):
            # Update max sum of second array that can fit before current position
            start_of_first = end_of_first - firstLen
            end_of_second = start_of_first
            start_of_second = end_of_second - secondLen
            current_second_sum = prefix_sum[end_of_second] - prefix_sum[start_of_second]
            max_second_sum = max(max_second_sum, current_second_sum)
          
            # Calculate sum of first array at current position
            current_first_sum = prefix_sum[end_of_first] - prefix_sum[start_of_first]
          
            # Update maximum total sum
            max_total_sum = max(max_total_sum, max_second_sum + current_first_sum)
      
        return max_total_sum
        '''
        print(prefix)
        #first find firstlen first and then non overlapping second len
        # and then backwards and max of both?
        window = firstLen
        start = end = 0
        for i in range(len(nums)-window+1):
            if prefix[i+window]-prefix[i]>first:
                first = prefix[i+window] - prefix[i]
                start = i
                end = i+window-1
                print("setting start at",start,"and end at",end)
        window = secondLen
        for i in range(len(nums)-window+1):
            if prefix[i+window] - prefix[i] > second and (i>end or i+window-1 < start):
                second = max(second,prefix[i+window]-prefix[i])
        mx1 = first+second
        #then restart
        print("max1",mx1,first,second,start,end)
        first=second = 0
        start=end=0
        window = secondLen
        for i in range(len(nums)-window+1):
            if prefix[i+window]-prefix[i] > second:
                second = prefix[i+window] - prefix[i]
                start = i
                end = i+window-1
        window = firstLen
        for i in range(len(nums)-window+1):
            if prefix[i+window] - prefix[i] > first and (i > end or i+window-1 < start):
                first = max(first, prefix[i+window] - prefix[i])
        mx2 = first+second
        print("mx2",mx2,first,second,start,end)
        return max(mx1,mx2)
        '''