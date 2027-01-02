class Solution {
public:
    int secondHighest(string s) {
        int max1 = -1;
        int max2 = -1;

        for(char c:s){
            if(isdigit(c)){
                int number = c - '0';
                if(number > max1){
                    max2 = max1;
                    max1 = number;
                }else if(number < max1 && number > max2 ){
                    max2 = number;
                }
            }
        }
        return max2;
    }
};