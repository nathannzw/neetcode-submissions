# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # fast and slow pointers method: get benefit of O(1) space complexity
        fast = slow = head

        while fast and fast.next: # fast one will reach the null end first, to protect None.next
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True

        return False