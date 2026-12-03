/*
Problem: Check If There Is A Direct Edge Between Two Vertices
Difficulty: Easy
Tags: N/A
URL: https://www.geeksforgeeks.org/problems/check-if-there-is-a-direct-edge-between-two-vertices/1
*/

class Solution:
    def checkEdge(self, adj, u, v):
    # code here
        neighbors = adj[u]
        if v in neighbors:
            return True
        return False