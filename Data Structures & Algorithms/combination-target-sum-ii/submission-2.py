class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        candidates.sort()

        lista = []
        def function(i,target, array):

            if target == 0 and array not in lista:
                lista.append(array.copy())
                return
            
            for j in range(i, len(candidates)):
                if candidates[j] > target:
                    break

                if j > i and candidates[j] == candidates[j-1]:
                    continue
                
                array.append(candidates[j])
                function(j+1, target - candidates[j], array)
                array.pop(-1)    

        function(0, target, [])
        return lista
        