# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        l1 = list1
        l2 = list2
        dummynode = ListNode(-1)
        temp  = dummynode

        while l1 is not None and l2 is not None:
            if  l1.val < l2.val:
                temp.next = l1
                temp = l1
                l1 = l1.next
            else:
                temp.next = l2
                temp =  l2
                l2 = l2.next

        if l1 is not None:
            temp.next = l1
        else :
            temp.next = l2
        return dummynode.next                    