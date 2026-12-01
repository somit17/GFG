/*
Problem: Find The Number Of Islands
Difficulty: Medium
Tags: N/A
URL: https://www.geeksforgeeks.org/problems/find-the-number-of-islands/1
*/

count = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c]=='L' and (r,c) not in visited:
                    count+=1
                    self.dfs(grid,visited,r,c)
                    
        return count
            
    def dfs(self,grid,visited,r,c):
        #Boundary check
        row_bound = 0 <= r < len(grid)
        col_bound = 0 <= c < len(grid[0])
        if not row_bound or not col_bound:
            return 
        
        if grid[r][c] == 'W':
            return 
        
        pos = (r,c)
        if pos in visited:
            return 
        
        visited.add(pos)
        for dr,dc in self.directions:
            nr,nc = dr + r,dc + c
            self.dfs(grid,visited,nr,nc)