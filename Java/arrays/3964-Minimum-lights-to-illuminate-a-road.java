/* 
# Problem: Leetcode 3964 - Minimum lights to illuminate a road
# Difficulty: Medium
# Link: https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/description/
# Time Complexity: O(n log n) due to intervals sorting 
# Space Complexity: O(n) as we use extra position array
# Approach: We use the given illumiation formula to mark the index of the interval of where are the boundaries of the 
# illumination. From these boundaries, we merge intervals to know which positions are illumniated and then mark them
# as 1 for illuminated positions and then we calculates runs of empty positions to know how
# many additional bulbs do we need
*/

import java.util.*;

class Solution {
    public int minLights(int[] lights) {
        List<List<Integer>> intervals = new ArrayList<>();
        int n = lights.length;
        for (int i=0;i<n;i++){
            if (lights[i]>0){
                List<Integer> temp = new ArrayList<>();
                int start = Math.max(0,i-lights[i]);
                int end = Math.min(n-1,i+lights[i]);
                temp.add(start);
                temp.add(end);
                intervals.add(temp);
            }
        }
        if (intervals.isEmpty()){
            return (n+2)/3;
        }
        //Collections.sort(intervals,Comparator.comparingInt(x->x.get(0)));
        Collections.sort(intervals,(a,b)->Integer.compare(a.get(0),b.get(0)));
        List<List<Integer>> merged = new ArrayList<>();
        int mx = intervals.get(0).get(1);
        int mn = intervals.get(0).get(0);
        for(int i=1;i<intervals.size();i++){
            if (mx<intervals.get(i).get(0)){
                List<Integer> temp = new ArrayList<>();
                temp.add(mn);
                temp.add(mx);
                merged.add(temp);
                mn = intervals.get(i).get(0);
                mx = intervals.get(i).get(1);
            }
            else{
                mx = Math.max(mx, intervals.get(i).get(1));
            }
        }
        List<Integer> temp = new ArrayList<>();
        temp.add(mn);
        temp.add(mx);
        merged.add(temp);
        //now make final list and then runs
        //array would run faster
        List<Integer> f = new ArrayList<>(Collections.nCopies(n,0));
        for (List<Integer> range: merged){
            int start = range.get(0);
            int end = range.get(1);
            for(int i=start;i<=end;i++){
                f.set(i,1);
            }
        }
        int run = 0;
        int ans = 0;
        for(int i=0;i<f.size();i++){
            if (f.get(i)==0) run++;
            else{
                ans+=(run+2)/3;
                run=0;
            }
        }
        if(run>0) ans+=(run+2)/3;
        return ans;

    }
}
