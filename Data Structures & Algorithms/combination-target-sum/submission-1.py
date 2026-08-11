class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        lista = []
        nums.sort()
        def function(i,target, array):

            if target == 0: 
                lista.append(array.copy())
                return
            
            for j in range(i, len(nums)):
                if nums[j] > target:
                    break
                
                array.append(nums[j])
                function(j, target- nums[j], array)
                array.pop()

        function(0, target, [])
        return lista


        