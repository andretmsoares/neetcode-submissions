class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        lista = []

        def function(i, atual, restante):
            if len(restante) == 0:
                lista.append(atual.copy())
                return
            
            for j in range(len(restante)):
                atual.append(restante[j])
                n = restante[j]
                restante.pop(j)
                function(j+1, atual, restante)
                restante.insert(j, n)
                atual.pop(-1)

        function(0, [], nums)
        return lista