class Solution {
    public boolean hasDuplicate(int[] nums) {
        boolean dupe = false; 
        for(int i=0;i<nums.length;i++){
            for(int j=0;j<nums.length;j++){
                if(i==j){
                    j++;
                }
                else if(nums[i]==nums[j]) {
                    dupe=true;
                    break;
                }
                
            }

        }
        return dupe;
    }
    
}