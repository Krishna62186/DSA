class Solution {
public:
    int threeSumClosest(vector<int>& nums, int target) {
        int ans = nums[0] + nums[1] + nums[2];
        sort(nums.begin(), nums.end());
        for(int  i = 0; i<nums.size(); i++){
            int j = i + 1;
            int k = nums.size()-1;
            while( j < k){
                int sum = nums[i] + nums[j] + nums[k];
                if(abs(ans - target) > abs(sum - target)){
                    ans = sum;
                }else if(sum > target){
                    k--;
                }else if(sum < target){
                    j++;
                }else{
                    return sum;
                }
            }

        }
        return ans;
    }
};