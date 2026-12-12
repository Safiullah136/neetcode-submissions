
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def __init__(self):
        self.visited = {}

    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        startNode = Node(node.val)
        self.visited[node.val] = startNode
        for n in node.neighbors:
            if n.val not in self.visited:
                neighbor = self.cloneGraph(n)
            else:
                neighbor = self.visited[n.val]
            startNode.neighbors.append(neighbor)

        return startNode