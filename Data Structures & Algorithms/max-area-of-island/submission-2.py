class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        m, n = len(grid), len(grid[0])

        def count_area(i,j):
            if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] == 0: return 0
            grid[i][j] = 0
            area = 1 + count_area(i-1,j) + count_area(i+1,j) + count_area(i,j-1) + count_area(i,j+1)
            return area

        max_area = 0
        for i in range(m):
            for j in range(n):
                possible_max_area = 0
                if grid[i][j] == 1:
                    possible_max_area += count_area(i,j)
                max_area = max(max_area, possible_max_area)

        return max_area
