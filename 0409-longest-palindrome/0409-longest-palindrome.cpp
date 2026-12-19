class Solution {
public:
    int longestPalindrome(string s) {
        unordered_map<char , int>mp;
        for(int i = 0; i<s.length(); i++){
            mp[s[i]]++;
        }
        int longest = 0;
        bool odd = false;
        for(auto it:mp){
            if(it.second %2==0){
                longest += it.second;
            }else{
                longest += it.second -1;
                odd = true;
            }
        }
        if(odd == true){
            longest ++;
        }
        return longest;
    }
};