# Problem: Leetcode 1845 - Seat reservation manager
# Difficulty: Medium
# Link: https://leetcode.com/problems/seat-reservation-manager/description/
# Time Complexity: O(n log n) + O(log n)
# Space Complexity: We initialize seats already in order so yes its already a min heap and then
# we need to pop from seats effectively so that the minimum seat number comes out and then on unserve we need to push
# to seats effectively so that the seat lands are right place. Since the data pool from where we push and pop is 
# constantly changing, the best solution is heap which is able to pop fast in O(log n) and also
# the heappush which adds the new value in O(log n) which works for 10^5 time complexity

class SeatManager:

    def __init__(self, n: int):
        self.seats = list(range(1,n+1)) #already sorted heap

    def reserve(self) -> int:
        return heapq.heappop(self.seats)

    def unreserve(self, seatNumber: int) -> None:
        heapq.heappush(self.seats,seatNumber)
        


# Your SeatManager object will be instantiated and called as such:
# obj = SeatManager(n)
# param_1 = obj.reserve()
# obj.unreserve(seatNumber)