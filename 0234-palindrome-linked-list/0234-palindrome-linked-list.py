# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# We follow 4 steps:
# 1. Find the middle of the linked list using slow and fast pointers.
# 2. Reverse the second half of the linked list.
# 3. Compare the first half with the reversed second half.
# 4. Return whether both halves are equal.
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        # step 1 to find the middle element 
        slow = head
        fast = head
        while(fast is not None and fast.next is not None):
            fast = fast.next.next
            slow = slow.next

        # step 2 reversse the second half
        prev = None
        current = slow

        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        #step 3 now compare the both halfs  
        first = head
        second = prev
        while second:
            if first.val != second.val:
                return False

            first = first.next
            second = second.next

        return True