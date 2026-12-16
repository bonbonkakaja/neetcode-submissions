"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        visited= {}
        def dfs(node):
            if node is None:
                return None 
            if node in visited:
                return visited[node]
            cpnode=Node(node.val)
            cpchild=[]
            visited[node]=cpnode
            for n in node.neighbors:
                
                cpn=dfs(n)
                if(cpn is not None):

                    cpchild.append(cpn)
            cpnode.neighbors=cpchild
            return cpnode
        root=dfs(node)
        return root
        
            

        