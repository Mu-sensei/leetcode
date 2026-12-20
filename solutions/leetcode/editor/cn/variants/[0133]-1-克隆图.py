class Solution(object):
    def cloneGraph(self, node):
        if not node:
            return None
        visited = {node: Node(node.val)}
        stack = [node]
        while stack:
            cur = stack.pop()
            for nb in cur.neighbors:
                if nb not in visited:
                    visited[nb] = Node(nb.val)
                    stack.append(nb)
                visited[cur].neighbors.append(visited[nb])
        return visited[node]
