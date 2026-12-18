# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0)
        dummy.next= head
        prev = dummy

        while prev.next is not None and prev.next.next is not None:
            a = prev.next
            b = a.next
            a.next = b.next
            b.next = a 
            prev.next = b
            prev = a
        return dummy.next    
