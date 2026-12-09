class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        row_len = len(grid[0])
        col_len = len(grid)
        islands = 0

        def is_one(i, j):
            return grid[i][j] == "1"

        def find_whole_island(i, j):
            if (i, j) in visited:
                return

            visited.add((i, j))

            if i > 0 and is_one(i-1, j):
                find_whole_island(i - 1, j)
            if j > 0 and is_one(i, j-1):
                find_whole_island(i, j - 1)
            if i < col_len - 1 and is_one(i+1, j):
                find_whole_island(i + 1, j)
            if j < row_len - 1 and is_one(i, j+1):
                find_whole_island(i, j + 1)


        for i, v in enumerate(grid):
            for j, w in enumerate(v):
                if w == "1" and not (i, j) in visited:
                    islands += 1
                    find_whole_island(i, j)
        
        print(islands)
        return islands
