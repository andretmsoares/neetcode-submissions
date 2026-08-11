class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        lista = []
        def function(i, array):
            
            if len(array) == k:
                lista.append(array.copy())
                return
            
            for j in range(i,n+1):
                
                array.append(j)
                function(j+1, array)
                array.pop(-1)
                
        function(1, [])
        return lista