class Solution(object):
    def buildTree(self, inorder, postorder):
        if not postorder:
            return None
        root = TreeNode(postorder[-1])
        stack = [root]
        i = len(inorder) - 1
        for val in reversed(postorder[:-1]):
            node = stack[-1]
            if node.val != inorder[i]:
                node.right = TreeNode(val)
                stack.append(node.right)
            else:
                while stack and stack[-1].val == inorder[i]:
                    node = stack.pop()
                    i -= 1
                node.left = TreeNode(val)
                stack.append(node.left)
        return root
