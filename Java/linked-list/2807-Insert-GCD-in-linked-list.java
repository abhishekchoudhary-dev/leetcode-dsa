
/* 
# Problem: Leetcode 2807 - Insert GCD in linked lists
# Difficulty: Medium
# Link: https://leetcode.com/problems/insert-gcd-in-linked-list/description/
# Time Complexity: O(n) as we do simple insertion
# Space Complexity: O(n//2) as we make half new nodes
# Approach: We basically see tht we need to do simple insertion in linked list which is easy
# so we traverse the nodes and for each pair we calculate their gcd with our helper function
# and add it between the nodes.
*/

  //Definition for singly-linked list.
  class ListNode {
      int val;
      ListNode next;
      ListNode() {}
      ListNode(int val) { this.val = val; }
      ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 }
 
class Solution {

    private int gcd(int a,int b){
        if(b==0) return a;
        return gcd(b,a%b);
    }
    public ListNode insertGreatestCommonDivisors(ListNode head) {
        ListNode current = head;
        while (current!=null && current.next!=null){
            int val = gcd(current.val,current.next.val);
            ListNode newNode = new ListNode(val,current.next);
            newNode.next = current.next;
            current.next = newNode;
            current = current.next.next;
        }
        return head;
    }
}