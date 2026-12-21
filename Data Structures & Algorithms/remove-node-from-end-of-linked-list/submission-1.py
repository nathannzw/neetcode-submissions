# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        advance = dummy
        trailing = dummy

        # Move advance n steps ahead
        for _ in range(n):
            advance = advance.next

        # Move both until advance reaches the last node
        while advance.next:
            advance = advance.next
            trailing = trailing.next

        # Skip the target node
        trailing.next = trailing.next.next

        return dummy.next