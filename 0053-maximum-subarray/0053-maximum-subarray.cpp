class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int maxi = nums[0];
        int nmaxi = nums[0];
        for(int i = 1; i<nums.size(); i++){
            maxi = max(maxi + nums[i] , nums[i]);
            nmaxi = max(nmaxi , maxi);
        }
        return nmaxi;
    }
};