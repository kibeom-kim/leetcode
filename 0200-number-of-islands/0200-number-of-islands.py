class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        def bfs(g, count, x, y):
            nonlocal rows, cols

            if not (0 <= x < rows) or not (0 <= y < cols) or g[x][y] != '1':
                return
            
            g[x][y] = count

            bfs(g, count, x+1, y)
            bfs(g, count, x-1, y)
            bfs(g, count, x, y+1)
            bfs(g, count, x, y-1)

    
        num_of_island = -1
        rows, cols = len(grid), len(grid[0])

        
        for x in range(rows):
            for y in range(cols):
                if grid[x][y] == '1':
                    bfs(grid, num_of_island, x, y)
                    num_of_island -= 1
        
        return num_of_island * (-1) -1

