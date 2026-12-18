# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        
        current = head
        dummy = ListNode(-1)
        dummy.next = head
        prev = dummy
        
        while current is  not None and current.next is not None:
            if current.val == current.next.val:
                while current.next is not None and current.val == current.next.val:
                    current = current.next
                prev.next = current.next

            else:
                prev = prev.next

            current = current.next     

        return dummy.next   