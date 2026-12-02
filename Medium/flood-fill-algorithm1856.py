/*
Problem: Flood Fill Algorithm1856
Difficulty: Medium
Tags: N/A
URL: https://www.geeksforgeeks.org/problems/flood-fill-algorithm1856/1
*/

originalColor = image[sr][sc]
        self.newColor = newColor
        self.dfs(image,sr,sc,visited,originalColor)
        return image

    def dfs(self,image,r,c,visited,originalColor):
        #Row and col bounds check
        row_bound = 0 <= r < len(image)
        col_bound = 0 <= c < len(image[0])
        
        if not row_bound or not col_bound:
            return 
        
        if image[r][c] != originalColor:
            return 
        
        pos = (r,c)
        if pos in visited:
            return
        
        visited.add(pos)
        image[r][c] = self.newColor
        for dr,dc in self.directions:
            nr,nc = r + dr,c + dc
            if (nr,nc) not in visited:
                self.dfs(image,nr,nc,visited,originalColor)