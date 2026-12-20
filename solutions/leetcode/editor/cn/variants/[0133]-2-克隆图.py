class Solution(object):
    def cloneGraph(self, node):
        if not node:
            return None
        visited = {}
        def dfs(cur):
            if cur in visited:
                return visited[cur]
            copy = Node(cur.val)
            visited[cur] = copy
            for nb in cur.neighbors:
                copy.neighbors.append(dfs(nb))
            return copy
        dfs(node)
        return visited[node]
