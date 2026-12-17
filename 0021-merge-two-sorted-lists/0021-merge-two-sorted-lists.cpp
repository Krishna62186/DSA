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
    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
        ListNode* L1 = list1;
        ListNode* L2 = list2;
        ListNode* dummynode = new ListNode(-1);
        ListNode* temp = dummynode;

        while(L1 != NULL && L2!= NULL){
            if(L1->val  < L2->val){
                temp->next = L1;
                temp = L1;
                L1 = L1->next;
            }else{
                temp->next = L2;
                temp= L2;
                L2 = L2->next;
            }
        }
        if(L1 != NULL)temp->next = L1;
        else temp->next = L2;
        return dummynode->next;
    }
};