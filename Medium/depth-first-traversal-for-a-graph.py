/*
Problem: Depth First Traversal For A Graph
Difficulty: Medium
Tags: N/A
URL: https://www.geeksforgeeks.org/problems/depth-first-traversal-for-a-graph/1
*/

class Solution:
    def dfs(self, adj):
        # code here
        visited = set()
        self.result = []
        self.dfs_traversal_helper(adj,0,visited)
        return self.result
        
    def dfs_traversal_helper(self,adj,src_node,visited):
        visited.add(src_node)
        self.result.append(src_node)
        for neighbor in adj[src_node]:
            if neighbor not in visited:
                self.dfs_traversal_helper(adj,neighbor,visited)