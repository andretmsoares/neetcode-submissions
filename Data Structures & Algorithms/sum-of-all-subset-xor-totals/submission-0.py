class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        
        def function(total, i) -> int:
            if i == len(nums): return total
            return function(total ^ nums[i], i+1) + function(total, i+1)  

        return function(0,0)

        
        