/*
Problem: Bfs Traversal Of Graph
Difficulty: Easy
Tags: N/A
URL: https://www.geeksforgeeks.org/problems/bfs-traversal-of-graph/1
*/

from collections import deque
class Solution:
    def bfs(self, adj):
        # code here
        visited = set()
        result = []
        queue = deque([0])
        visited.add(0)
        
        while queue:
            node = queue.popleft()
            result.append(node)
            for neighbor in adj[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return result