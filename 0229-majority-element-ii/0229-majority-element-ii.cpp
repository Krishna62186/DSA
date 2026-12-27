class Solution {
public:
    vector<int> majorityElement(vector<int>& nums) {
        unordered_map<int , int>mp;
        int check = nums.size() / 3;
        for(int i =0; i<nums.size(); i++){
            mp[nums[i]]++;
        }
        vector<int>ans;
        for(auto it:mp){
            if(it.second >  check){
                ans.push_back(it.first);
            }
        }
        sort(ans.begin() , ans.end());
        return ans;
    }
};