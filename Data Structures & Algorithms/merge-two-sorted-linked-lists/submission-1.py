# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = node = ListNode() # dummy is to save merged head, node will be the last node in merged linked list

        while list1 and list2:
            if list1.val < list2.val:
                node.next = list1 
                list1 = list1.next
            else:
                node.next= list2
                list2 = list2.next
            node = node.next # update the current last node for merged list

        node.next = list1 if list1 else list2 # add the rest of the remaining list to merged list, can also use node.next = list1 or list2

        return dummy.next