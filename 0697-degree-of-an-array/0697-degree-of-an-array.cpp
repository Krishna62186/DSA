class Solution {
public:
    int findShortestSubArray(vector<int>& nums) {
        // calculate the first and the last index
        // the length is the lastindex - firstindex + 1

        unordered_map<int, int>mp;
        unordered_map<int , int>first;
        unordered_map<int , int>last;

        for(int i = 0; i<nums.size(); i++){
            mp[nums[i]]++;

            if(first.find(nums[i]) == first.end()){
                first[nums[i]] = i;
            }
            last[nums[i]] = i;

        }
        int degree = 0;
        int ans = nums.size();
        for(auto it:mp){
            int num = it.first;
            int count = it.second;

            if(count > degree){
                degree = count;
                ans = last[num] - first[num] + 1;

            }else if(count == degree){
                ans = min(ans , last[num] - first[num] + 1);
            }
        }
        return ans;


    }
};