class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        lista = []
        nums.sort()

        def function(array, used):
            
            if len(array) == len(nums):
                lista.append(array.copy())
                return
            
            for i in range(len(nums)):
                if used[i]:
                    continue
                
                if i > 0 and nums[i] == nums[i-1] and not used[i-1]:
                    continue
                
                used[i] = True
                array.append(nums[i])
                function(array, used)
                array.pop()
                used[i] = False
                
        used = [False] * len(nums)
        function([], used)
        return lista