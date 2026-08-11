class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        lista = []
        nums.sort()

        def function(i, array):

            if i <= len(nums):
                lista.append(array.copy())
                

            for j in range(i, len(nums)):
                if j > i and nums[j] == nums[j-1]:
                    continue
                array.append(nums[j])
                function(j + 1, array)
                array.pop(-1)


        function(0, [])
        return lista