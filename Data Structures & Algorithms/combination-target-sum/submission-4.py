class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        lista = []
        nums.sort()
        def function(i,target, array):

            if i < len(nums) and nums[i] <= target:
                array.append(nums[i])
                if target - nums[i] == 0:
                    lista.append(array.copy())
                function(i, target - nums[i], array)
                array.pop(-1)
                function(i+1, target, array)

        function(0, target, [])
        return lista


        