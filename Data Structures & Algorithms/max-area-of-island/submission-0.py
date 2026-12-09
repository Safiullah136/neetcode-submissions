class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        row_len = len(grid[0])
        col_len = len(grid)
        max_island_len = 0

        def is_one(i, j):
            return grid[i][j] == 1

        def find_whole_island(i, j):
            island_len = 0
            if (i, j) in visited:
                return island_len

            visited.add((i, j))
            island_len += 1

            if i > 0 and is_one(i-1, j):
                island_len += find_whole_island(i - 1, j)
            if j > 0 and is_one(i, j-1):
                island_len += find_whole_island(i, j - 1)
            if i < col_len - 1 and is_one(i+1, j):
                island_len += find_whole_island(i + 1, j)
            if j < row_len - 1 and is_one(i, j+1):
                island_len += find_whole_island(i, j + 1)

            return island_len


        for i, v in enumerate(grid):
            for j, w in enumerate(v):
                if w == 1 and not (i, j) in visited:
                    island_len = find_whole_island(i, j)
                    print(island_len)
                    max_island_len = max(island_len, max_island_len)
    
        return max_island_len
