# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # detect midpoint using slow/fast pointers
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # slow is now the midpoint, now reverse second half of list
        second = slow.next
        slow.next = prev = None
        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp

        # second half reversed, now we can merge the two halves
        first, second = head, prev # prev is start of the reversed second half
        while second: # second half can be shorter
            temp1, temp2 = first.next, second.next
            first.next = second # point first node of first half to first node of second half
            second.next = temp1 # point first node of second half to second node of first half       
            first, second = temp1, temp2 # move to next iteration -> repeat 
            