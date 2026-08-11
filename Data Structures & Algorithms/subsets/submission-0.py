class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        def function(i, array, subsets):
 
            if i < len(nums):
                array.append(nums[i])
                subsets.append(array.copy())
                function(i+1, array, subsets)
                array.pop(-1)
                function(i+1, array, subsets)

        subsets = [[]]
        function(0, [], subsets)
        return subsets

