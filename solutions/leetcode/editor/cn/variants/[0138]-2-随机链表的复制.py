class Solution(object):
    def copyRandomList(self, head):
        if not head:
            return None
        mp = {None: None}
        def dfs(node):
            if node not in mp:
                new = Node(node.val)
                mp[node] = new
                new.next = dfs(node.next)
                new.random = dfs(node.random)
            return mp[node]
        return dfs(head)
