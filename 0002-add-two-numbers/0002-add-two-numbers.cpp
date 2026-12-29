/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        ListNode*temp1 = l1;  // to traverse the first linkedlist
        ListNode* temp2 = l2; // to traverse the second linked list
        ListNode* dummy = new ListNode(0);
        ListNode* curr = dummy; // to traverse the carry 

        int carry = 0;

        while(temp1 != nullptr || temp2 != nullptr || carry != 0){
            int sum = carry;

            if(temp1 != nullptr){
                sum += temp1->val;
                temp1 = temp1->next;
            }
            if(temp2 != nullptr){
                sum += temp2->val;
                temp2 = temp2->next;
            }
            carry = sum/10;  // gives the carry

            curr->next = new ListNode(sum%10);    // gives the digit to store
            curr = curr->next;
        }
        return dummy->next;

    }
};