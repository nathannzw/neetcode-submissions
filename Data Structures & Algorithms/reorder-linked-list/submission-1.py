# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        # mid point detection -> similar to basic cycle detection (can also initialize fast pointer one step ahead)
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        # at this point, slow pointer is at the midpoint of the linked list 
        # reverse the second half
        second = slow.next # head of second half of linked list
        prev = slow.next = None # end of first half should point to null, will be last node when algo finish

        while second: # follow standard linked list reversal where second is curr, prev is prev
            temp = second.next # keep reference to second node
            second.next = prev # replace link with node before
            prev = second # pre-set new prev to current node
            second = temp # move to next node
        # at this point, second half is reversed
        # merge two halves
        first, second = head, prev # recall we return prev as the reversed linked list head for standard reversal question
        while second: # second half can be shorter than first half
            temp1, temp2 = first.next, second.next # need to store the next node in each of the two halves because breaking links
            first.next = second # link first node of first list to first node of second list
            second.next = temp1 # link first node of second list to second node of first list
            first, second = temp1, temp2 # move to the next iteration and repeat
        
        

