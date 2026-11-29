# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev, curr = None, head

        while curr: # if curr becomes None means process is finished
            temp = curr.next
            curr.next = prev
            prev = curr # to pre-set new curr.prev before curr moves to new one
            curr = temp # move to next node is last step
        return prev